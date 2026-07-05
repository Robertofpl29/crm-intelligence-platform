"""
rfm_clustering.py

1. Trae las metricas RFM desde Postgres (mismo query de rfm_query.sql)
2. Escala los datos y prueba varios valores de k con el metodo del codo
   y silhouette score
3. Entrena KMeans con el mejor k
4. Reduce a 2D con PCA para poder graficar los clusters
5. Etiqueta cada cluster con un nombre de negocio (VIP, En riesgo, etc.)
   segun el promedio de R, F, M de ese cluster
6. Guarda un CSV con el resultado, listo para cargar a Postgres
   (load_segments.py) y para llevar a Power BI
"""

import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from dotenv import load_dotenv

load_dotenv()

DB_URL = (
    f"postgresql+psycopg2://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '5432')}"
    f"/{os.getenv('DB_NAME')}"
)

RFM_QUERY = """
SELECT
    c.contact_id,
    c.first_name,
    c.last_name,
    comp.company_name,
    (CURRENT_DATE - MAX(d.closed_at)::date) AS recency_days,
    COUNT(d.deal_id) AS frequency,
    ROUND(SUM(d.amount), 2) AS monetary
FROM contacts c
JOIN deals d ON c.contact_id = d.contact_id
JOIN companies comp ON c.company_id = comp.company_id
WHERE d.stage = 'Closed Won' AND d.closed_at IS NOT NULL
GROUP BY c.contact_id, c.first_name, c.last_name, comp.company_name;
"""

OUTPUT_CSV = os.path.join("data", "customer_segments.csv")
OUTPUT_PLOT = os.path.join("docs", "segment_clusters.png")


def load_rfm(engine):
    df = pd.read_sql(RFM_QUERY, engine)
    df["recency_days"] = df["recency_days"].astype(int)
    return df


def find_best_k(X_scaled, k_range=range(2, 8)):
    """Prueba varios k, imprime inertia (codo) y silhouette score."""
    print("\nk | inertia (codo) | silhouette score")
    print("-" * 40)
    scores = {}
    for k in k_range:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = km.fit_predict(X_scaled)
        sil = silhouette_score(X_scaled, labels)
        scores[k] = sil
        print(f"{k} | {km.inertia_:10.1f}      | {sil:.3f}")
    best_k = max(scores, key=scores.get)
    print(f"\n-> k elegido automaticamente (mayor silhouette): {best_k}")
    print("   (revisa el 'codo' en la columna de inertia; si otro k te")
    print("    convence mas para el negocio, puedes forzarlo manualmente)")
    return best_k


def label_segments(df, centroids):
    """
    Asigna una etiqueta de negocio UNICA a cada cluster, usando un puntaje
    compuesto en vez de comparar solo contra la mediana (que puede hacer
    que dos clusters distintos caigan en la misma etiqueta).

    Logica:
    1. "Nuevo" se detecta aparte: frecuencia baja (<=1.5) y recencia
       reciente (compraron una sola vez, hace poco).
    2. El resto de clusters se ordena por un puntaje compuesto:
       mientras menor la recencia y mayor la frecuencia/monto, mejor.
    3. Se reparten etiquetas de mejor a peor: VIP, Leal, Tibio,
       En riesgo, Inactivo, Perdido (se usan las que hagan falta
       segun cuantos clusters haya).
    """
    c = centroids.copy()

    # z-scores ENTRE CLUSTERS (no entre clientes) para poder rankearlos
    z_recency = -(c["recency_days"] - c["recency_days"].mean()) / c["recency_days"].std(ddof=0)
    z_freq = (c["frequency"] - c["frequency"].mean()) / c["frequency"].std(ddof=0)
    z_monetary = (c["monetary"] - c["monetary"].mean()) / c["monetary"].std(ddof=0)
    c["score"] = z_recency.fillna(0) + z_freq.fillna(0) + z_monetary.fillna(0)

    r_median = df["recency_days"].median()

    labels = {}
    # Paso 1: detectar "Nuevo" aparte (compra unica y reciente)
    nuevo_mask = (c["frequency"] <= 1.5) & (c["recency_days"] <= r_median)
    for cluster_id in c[nuevo_mask].index:
        labels[cluster_id] = "Nuevo"

    # Paso 2: el resto, ordenado de mejor a peor puntaje
    remaining = c[~c.index.isin(labels.keys())].sort_values("score", ascending=False)
    pool = ["VIP", "Leal", "Tibio", "En riesgo", "Inactivo", "Perdido"]
    for i, cluster_id in enumerate(remaining.index):
        labels[cluster_id] = pool[min(i, len(pool) - 1)]

    return labels


def main():
    engine = create_engine(DB_URL)
    df = load_rfm(engine)
    print(f"Contactos con RFM calculado: {len(df)}")

    features = ["recency_days", "frequency", "monetary"]
    X = df[features].copy()

    # log-transform para frequency y monetary (suelen estar sesgados)
    X["frequency"] = np.log1p(X["frequency"])
    X["monetary"] = np.log1p(X["monetary"])

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    best_k = find_best_k(X_scaled)

    kmeans = KMeans(n_clusters=best_k, random_state=42, n_init=10)
    df["cluster"] = kmeans.fit_predict(X_scaled)

    # PCA a 2D para graficar
    pca = PCA(n_components=2, random_state=42)
    coords = pca.fit_transform(X_scaled)
    df["pca_x"] = coords[:, 0]
    df["pca_y"] = coords[:, 1]
    var_explained = pca.explained_variance_ratio_.sum() * 100
    print(f"\nVarianza explicada por los 2 componentes PCA: {var_explained:.1f}%")

    # Centroides en escala ORIGINAL (no escalada) para poder interpretarlos
    centroids = df.groupby("cluster")[features].mean()
    print("\nCentroides por cluster (promedio real de R, F, M):")
    print(centroids.round(1))

    label_map = label_segments(df, centroids)
    df["segment_label"] = df["cluster"].map(label_map)

    print("\nSegmentos asignados:")
    print(df["segment_label"].value_counts())

    # Guardar CSV para Power BI y para load_segments.py
    os.makedirs("data", exist_ok=True)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"\nResultado guardado en {OUTPUT_CSV}")

    # Grafico de los clusters en 2D
    os.makedirs("docs", exist_ok=True)
    plt.figure(figsize=(9, 6))
    for label in df["segment_label"].unique():
        subset = df[df["segment_label"] == label]
        plt.scatter(subset["pca_x"], subset["pca_y"], label=label, alpha=0.6)
    plt.title("Segmentos de clientes (PCA 2D)")
    plt.xlabel("Componente principal 1")
    plt.ylabel("Componente principal 2")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_PLOT, dpi=150)
    print(f"Grafico guardado en {OUTPUT_PLOT}")


if __name__ == "__main__":
    main()