import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
    classification_report,
    accuracy_score,
    roc_curve,
    auc,
)
from sklearn.inspection import permutation_importance, PartialDependenceDisplay
from sklearn.tree import plot_tree

warnings.filterwarnings("ignore")

# 数据集目录：按你的本地路径设置
DATA_DIR = Path(r"\机械学习\heart+disease")

# 输出目录：保存所有图片和指标
OUT_DIR = DATA_DIR / "rf_output"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 中文字体设置，防止中文标题乱码
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False

# UCI Heart Disease 标准 14 列字段
# 前 13 列为特征，最后一列 num 为原始目标变量
COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
    "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num"
]
FEATURES = COLUMNS[:-1]

# 数值型字段
NUM_COLS = ["age", "trestbps", "chol", "thalach", "oldpeak"]

# 类别型字段，本数据集中已用数字编码
CAT_COLS = ["sex", "cp", "fbs", "restecg", "exang", "slope", "ca", "thal"]


# ============================================================
# 1. 引入数据：自动查找数据文件
# ============================================================
def find_data_file(data_dir: Path) -> Path:
    """在数据目录中自动查找常见心脏病数据文件。"""
    candidates = [
        "heart.csv",
        "processed.cleveland.data",
        "cleveland.data",
        "processed.cleveland.csv",
    ]

    # 先查一级目录
    for name in candidates:
        f = data_dir / name
        if f.exists():
            return f

    # 再递归查找
    for name in candidates:
        matches = list(data_dir.rglob(name))
        if matches:
            return matches[0]

    raise FileNotFoundError(
        f"在 {data_dir} 中未找到数据文件。请确认存在 heart.csv 或 processed.cleveland.data。"
    )


def load_heart_data(path: Path) -> pd.DataFrame:
    """读取 heart.csv 或 UCI 原始 .data 文件，并统一目标列为 target。"""
    if path.suffix.lower() == ".csv":
        # heart.csv 一般有表头
        df = pd.read_csv(path, na_values="?")
        df.columns = [str(c).strip().lower() for c in df.columns]
    else:
        # UCI 原始 processed.cleveland.data 没有表头，缺失值用 ? 表示
        df = pd.read_csv(path, header=None, names=COLUMNS, na_values="?")

    # 统一目标列名：target 或 num -> target
    if "target" not in df.columns:
        if "num" in df.columns:
            df = df.rename(columns={"num": "target"})
        else:
            df = df.rename(columns={df.columns[-1]: "target"})

    # 检查标准特征列是否齐全
    missing_cols = [c for c in FEATURES if c not in df.columns]
    if missing_cols:
        raise ValueError(f"数据缺少字段：{missing_cols}。当前列名：{list(df.columns)}")

    # 只保留 13 个特征 + 目标列
    df = df[FEATURES + ["target"]].copy()
    return df


# 导入数据
data_file = find_data_file(DATA_DIR)
print("读取数据文件：", data_file)
df = load_heart_data(data_file)

print("\n原始数据形状：", df.shape)
print("\n原始缺失值情况：")
print(df.isna().sum())


# ============================================================
# 2. 数据预处理和类型转化
# ============================================================
# 2.1 目标变量处理
df["target"] = pd.to_numeric(df["target"], errors="coerce")
df = df.dropna(subset=["target"]).copy()

# UCI 原始 num：0 表示无病，1-4 表示有病，因此 >0 转为 1
# 如果 heart.csv 中 target 已经是 0/1，则保持不变
if df["target"].nunique() > 2 or df["target"].max() > 1:
    df["target"] = (df["target"] > 0).astype(int)
else:
    df["target"] = df["target"].astype(int)

print("\n目标变量分布：")
print(df["target"].value_counts().sort_index())

# 2.2 缺失值处理与字段转化
# 数值字段：转数值，缺失用中位数填充
for col in NUM_COLS:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].median())

# 类别字段：转数值，缺失用众数填充
# 原始 UCI 中 ca、thal 可能有 "?"，读取时已转为 NaN
for col in CAT_COLS:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].mode()[0])
    df[col] = df[col].astype(int)

print("\n预处理后缺失值情况：")
print(df.isna().sum())

# 2.3 设置字段
X = df[FEATURES].copy()
y = df["target"].copy()

print("\n特征字段：", FEATURES)
print("目标字段：target")


# ============================================================
# 3. 随机森林模型建立与解释
# ============================================================
# 3.1 切分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("\n训练集形状：", X_train.shape, y_train.shape)
print("测试集形状：", X_test.shape, y_test.shape)

# 3.2 建立随机森林模型
rf = RandomForestClassifier(
    n_estimators=500,
    max_depth=None,
    min_samples_leaf=2,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1,
    oob_score=True
)

rf.fit(X_train, y_train)

print("\n随机森林 OOB 分数：", round(rf.oob_score_, 4))

# 预测
y_pred = rf.predict(X_test)
y_prob = rf.predict_proba(X_test)[:, 1]


# ============================================================
# 4. 决策树可视化
# ============================================================
# 随机森林由多棵树组成，这里展示第一棵树，限制显示深度为 3，便于观察
fig, ax = plt.subplots(figsize=(20, 10))
plot_tree(
    rf.estimators_[0],
    feature_names=FEATURES,
    class_names=["No Disease", "Disease"],
    filled=True,
    rounded=True,
    max_depth=3,
    fontsize=8,
    proportion=True,
    ax=ax
)
ax.set_title("随机森林中的一棵决策树（显示深度=3）", fontsize=14)
fig.tight_layout()
fig.savefig(OUT_DIR / "03_decision_tree.png", dpi=300, bbox_inches="tight")
plt.close(fig)


# ============================================================
# 5. 基于混淆矩阵的分类评价指标
# ============================================================
# 5.1 混淆矩阵
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])
tn, fp, fn, tp = cm.ravel()

acc = accuracy_score(y_test, y_pred)

# 5.2 计算 Sensitivity 和 Specificity
sensitivity = tp / (tp + fn) if (tp + fn) != 0 else np.nan   # 召回率 / 灵敏度
specificity = tn / (tn + fp) if (tn + fp) != 0 else np.nan   # 特异度

print("\n================ 分类评价指标 ================")
print(f"混淆矩阵：\n{cm}")
print(f"TN={tn}, FP={fp}, FN={fn}, TP={tp}")
print(f"Accuracy    = {acc:.4f}")
print(f"Sensitivity = {sensitivity:.4f}")
print(f"Specificity = {specificity:.4f}")

print("\nClassification Report：")
print(classification_report(
    y_test, y_pred,
    target_names=["No Disease(0)", "Disease(1)"],
    digits=4
))

# 绘制混淆矩阵
fig, ax = plt.subplots(figsize=(6, 5))
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["No Disease", "Disease"]
)
disp.plot(ax=ax, cmap="Blues", values_format="d", colorbar=False)
ax.set_title("混淆矩阵 Confusion Matrix")
fig.tight_layout()
fig.savefig(OUT_DIR / "01_confusion_matrix.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# 5.3 绘制 ROC 曲线
fpr, tpr, thresholds = roc_curve(y_test, y_prob)
roc_auc = auc(fpr, tpr)

fig, ax = plt.subplots(figsize=(6, 5))
ax.plot(fpr, tpr, color="darkorange", lw=2, label=f"ROC curve (AUC = {roc_auc:.4f})")
ax.plot([0, 1], [0, 1], color="navy", lw=1, linestyle="--", label="Random guess")
ax.set_xlim([0.0, 1.0])
ax.set_ylim([0.0, 1.05])
ax.set_xlabel("False Positive Rate")
ax.set_ylabel("True Positive Rate")
ax.set_title("ROC 曲线")
ax.legend(loc="lower right")
fig.tight_layout()
fig.savefig(OUT_DIR / "02_roc_curve.png", dpi=300, bbox_inches="tight")
plt.close(fig)


# ============================================================
# 6. 部分依赖图 PDP 和排列重要性
# ============================================================
# 6.1 排列重要性
perm_result = permutation_importance(
    rf,
    X_test,
    y_test,
    n_repeats=10,
    random_state=42,
    scoring="roc_auc",
    n_jobs=-1
)

sorted_idx = np.argsort(perm_result.importances_mean)
feature_names_arr = np.array(FEATURES)

fig, ax = plt.subplots(figsize=(8, 6))
ax.barh(
    feature_names_arr[sorted_idx],
    perm_result.importances_mean[sorted_idx],
    xerr=perm_result.importances_std[sorted_idx],
    color="steelblue"
)
ax.set_xlabel("Permutation Importance（ROC-AUC 下降）")
ax.set_title("排列重要性 Permutation Importance")
fig.tight_layout()
fig.savefig(OUT_DIR / "04_permutation_importance.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# 6.2 一维 PDP
features_1d = ["age", "thalach", "chol", "oldpeak"]

disp_1d = PartialDependenceDisplay.from_estimator(
    rf,
    X_test,
    features=features_1d,
    kind="average",
    grid_resolution=50
)
disp_1d.figure_.suptitle("一维部分依赖图 PDP", fontsize=14)
disp_1d.figure_.set_size_inches(12, 8)
disp_1d.figure_.tight_layout()
disp_1d.figure_.savefig(OUT_DIR / "05_pdp_1d.png", dpi=300, bbox_inches="tight")
plt.close(disp_1d.figure_)

# 6.3 二维 PDP：age × thalach
disp_2d = PartialDependenceDisplay.from_estimator(
    rf,
    X_test,
    features=[("age", "thalach")],
    kind="average",
    grid_resolution=30
)
disp_2d.figure_.suptitle("二维部分依赖图 PDP：age × thalach", fontsize=14)
disp_2d.figure_.set_size_inches(7, 6)
disp_2d.figure_.tight_layout()
disp_2d.figure_.savefig(OUT_DIR / "06_pdp_2d_age_thalach.png", dpi=300, bbox_inches="tight")
plt.close(disp_2d.figure_)


# ============================================================
# 7. 保存评价指标到 txt，便于实验报告截图
# ============================================================
metrics_text = f"""实验四 随机森林心脏病预测评价指标
数据文件：{data_file}
训练集形状：{X_train.shape}
测试集形状：{X_test.shape}
OOB Score：{rf.oob_score_:.4f}

混淆矩阵：
{cm}

TN={tn}, FP={fp}, FN={fn}, TP={tp}
Accuracy    = {acc:.4f}
Sensitivity = {sensitivity:.4f}
Specificity = {specificity:.4f}
ROC_AUC     = {roc_auc:.4f}

Classification Report：
{classification_report(y_test, y_pred, target_names=["No Disease(0)", "Disease(1)"], digits=4)}
"""

with open(OUT_DIR / "metrics.txt", "w", encoding="utf-8") as f:
    f.write(metrics_text)

print("\n全部图片和指标已保存到：")
print(OUT_DIR)
print("\n生成文件：")
for p in sorted(OUT_DIR.glob("*")):
    print(" -", p.name)