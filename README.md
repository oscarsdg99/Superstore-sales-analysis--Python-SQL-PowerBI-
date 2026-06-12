# Retail sales performance analysis (Superstore dashboard)

### Language / Idioma
[English Version](#english-version) | [Versión en Español](#versión-en-español)

---

## English Version

## Project Background

Superstore (fictional US-based retail chain) operates across four regions selling Furniture, Office Supplies, and Technology products. Despite generating over **$2.3M in annual revenue**, the business carries significant profitability challenges: nearly **1 in 5 orders (18.7%) results in a net loss**, and an entire region is unprofitable across all customer segments.

This project performs a full-stack data analysis on Superstore's transactional data, combining Python-based EDA, SQL aggregations, and a Power BI dashboard to surface the root causes of margin erosion and identify actionable opportunities to improve profitability.

**Key Business Questions:**
1. Which product categories and sub-categories drive profit — and which destroy it?
2. What is the relationship between discount levels and profitability?
3. Which regions and states are underperforming, and why?
4. How does customer segment performance vary across regions?

---

## Data Structure

The analysis was conducted on Superstore's complete sales dataset, containing **9,994 order records** across 13 original variables and 2 engineered features. The dataset covers transactions across the United States.

### Key Variables:
- **Sales Metrics:** `sales`, `profit`, `discount`, `quantity`
- **Engineered Features:** `profit_margin`, `revenue_after_discount`
- **Product Hierarchy:** `category`, `sub_category`
- **Geography:** `region`, `state`, `postal_code`
- **Customer:** `segment`

**Dataset Source:** [Sample Superstore Dataset (Kaggle)](https://www.kaggle.com/datasets/bravehart101/sample-supermarket-dataset)

---

## Executive Summary

### Summary of Findings

![Page 1 - Executive Overview](visualizations/Superstore_Dashboard-1.png)

The analysis reveals that **discounting strategy is the primary driver of margin erosion** at Superstore. While Technology leads both in revenue ($836K) and profit ($145K), the Furniture category generates $742K in revenue while barely breaking even, a direct consequence of average discounts exceeding 20% on its most problematic sub-categories.

The most critical finding is the identification of **Tables** as the single most loss-making sub-category, with a **net loss of $17.7K** despite $207K in revenue, driven by an average discount of 26.3%. Orders with discounts above 30% generate an average loss of **$156 per order**, compared to an average gain of **$67 for undiscounted orders**.

Geographically, the **Central region is structurally unprofitable** across all three customer segments (Consumer, Corporate, and Home Office), suggesting a pricing or discount-policy issue rather than a demand problem.

**Current Business Impact:**
- Total revenue: **$2.30M**
- Total profit: **$286K** — an overall margin of only **12.4%**
- Orders with negative profit: **18.7%** (1 in 5 orders loses money)
- Sub-categories with net losses: **3** (Tables, Bookcases, Supplies)

---

## Methodology — Analysis Workflow

This project was built on a three-stage methodology leveraging Python, SQL, and Power BI. The process began with data cleaning and Exploratory Data Analysis (EDA) in Python, where the raw dataset was standardised, enriched with derived metrics, and explored through six visualisations. In the second stage, the cleaned data was loaded into a SQLite database and analysed through seven SQL queries to surface category, regional, discount, and segment performance. Finally, these insights were translated into a four-page interactive Power BI dashboard, enabling stakeholders to filter by category, region, and segment across all views.

---

## Key Findings

### 1. Discount Policy is Destroying Margins

![Discount and Sub-Category Analysis](visualizations/Superstore_Dashboard-4.png)

Discounting above 30% is categorically unprofitable. The analysis shows a clear inflection point at approximately **20% discount**, beyond which the average order shifts from profitable to loss-making. Orders with no discount average **$67 in profit**; orders with discounts above 50% average **-$105**, a swing of $172 per order. The data strongly suggests that current discount authorisation thresholds need to be revised.

---

### 2. Technology Leads, Furniture Barely Breaks Even

![Sales and Profit Overview](visualizations/02_overview.png)

Across the three product categories, Technology is the clear profit driver, generating a **15.61% average margin** on $836K in revenue, led by Copiers ($55K profit, 31.72% margin) and Phones ($44K profit). Office Supplies performs solidly at scale. Furniture, despite being the second-highest revenue category at $742K, delivers a margin of only **3.9%** (essentially a break-even category). The scatter plot of profit vs. sales per order reveals that Furniture orders are disproportionately clustered below the zero-profit line, confirming that the volume is not translating into value.

---

### 3. Central Region is Structurally Unprofitable

![Page 2 - Regional Analysis](visualizations/Superstore_Dashboard-2.png)

The regional breakdown reveals a stark geographic divide. West ($108K profit) and East ($92K profit) drive the majority of profitability, while Central is the sole region with a **net loss of -$39K** and an **negative average margin of -10.38%**. Critically, this underperformance is not concentrated in any single customer segment: Consumer, Corporate, and Home Office are all unprofitable in Central, ruling out a segment-mix explanation. This points to a systemic issue.

---

### 4. Sub-Category Performance Varies Wildly

![Page 3 - Product Performance](visualizations/Superstore_Dashboard-3.png)

At the sub-category level, hree sub-categories have negative total profit: Tables (-$17.7K), Bookcases (-$3.5K), and Supplies (-$1.2K). Notably, Binders generate $203K in revenue, being the fourth-highest among all sub-categories, yet post a **-19.9% average margin**, meaning every Binder sale on average loses money. The correlation between high average discount and negative margin is consistent across all three loss-making sub-categories.

---

### 5. Discount Buckets Reveal a Clear Break-Even Threshold

![Page 4 - Discount Impact](visualizations/Superstore_Dashboard-4.png)

The SQL-derived discount bucket analysis quantifies the exact cost of discounting. Orders at 0% discount earn an average of **$67 profit**. Going up and then down before turning negative at 21–30% (-$46). This creates a clear, actionable threshold: **no order should receive a discount above 20%** without explicit business justification, as the data shows this is the point at which profitability consistently inverts.

---

## Business Recommendations

1. **Revise Discount Authorisation Policy**
   - Set a hard cap of **20% maximum discount** without manager approval.
   - Require business case justification for any discount above 30%.
   - Estimated impact: convert ~1300 currently loss-making orders to profitable.

2. **Review Furniture Sub-Category Pricing**
   - Audit Tables and Bookcases cost structures: both are loss-making at scale.
   - Consider discontinuing high-volume, low-margin SKUs within these sub-categories.

3. **Central Region Pricing Investigation**
   - Conduct a discount-pattern audit specific to the Central region.
   - Compare Central's avg discount rates vs. other regions by sub-category.


---

## Summary of Key Findings

1. **Discounts above 20% consistently lose money**: the break-even threshold is clear and actionable.
2. **Furniture is a drag on overall profitability**: $741K revenue, only 3.9% margin.
3. **Tables is the single biggest profit drain**: -$17.7K net loss, 26.1% avg discount.
4. **Central region is unprofitable across all segments**: structural, not segment-specific.
5. **Technology is the profit engine**: 15.6% margin, led by Copiers at 31.7%.
6. **1 in 5 orders loses money**: 18.7% of all orders have negative profit.

---

## Tools & Technologies

Python (pandas, matplotlib, seaborn): Cleaning, feature engineering, exploratory charts
SQL (SQLite): Aggregations, window functions, discount bucketing
Power BI Desktop: Interactive 4-page dashboard
Git / GitHub: Project documentation and code sharing

---

[Back to top](#retail-sales-performance-analysis-superstore-dashboard)"

---

## Versión en Español

## Antecedentes del Proyecto

Superstore (cadena minorista ficticia con sede en EE. UU.) opera en cuatro regiones vendiendo productos de Muebles, Suministros de Oficina y Tecnología. A pesar de generar más de **$2.3M en ingresos anuales**, el negocio enfrenta importantes desafíos de rentabilidad: casi **1 de cada 5 pedidos (18.7%) genera una pérdida neta**, y una región completa no es rentable en todos los segmentos de clientes.

Este proyecto realiza un análisis de datos de extremo a extremo sobre los datos transaccionales de Superstore, combinando EDA basado en Python, agregaciones SQL y un dashboard en Power BI para identificar las causas principales de la erosión de márgenes y detectar oportunidades accionables para mejorar la rentabilidad.

**Preguntas Clave del Negocio:**
1. ¿Qué categorías y subcategorías de productos generan ganancias y cuáles las destruyen?
2. ¿Cuál es la relación entre los niveles de descuento y la rentabilidad?
3. ¿Qué regiones y estados tienen un bajo rendimiento y por qué?
4. ¿Cómo varía el desempeño de los segmentos de clientes entre regiones?

---

## Estructura de los Datos

El análisis se realizó sobre el conjunto completo de datos de ventas de Superstore, que contiene **9.994 registros de pedidos** distribuidos en 13 variables originales y 2 características derivadas. El conjunto de datos cubre transacciones en todo Estados Unidos.

### Variables Clave:
- **Métricas de Ventas:** `sales`, `profit`, `discount`, `quantity`
- **Características Derivadas:** `profit_margin`, `revenue_after_discount`
- **Jerarquía de Productos:** `category`, `sub_category`
- **Geografía:** `region`, `state`, `postal_code`
- **Cliente:** `segment`

**Fuente del Conjunto de Datos:** [Sample Superstore Dataset (Kaggle)](https://www.kaggle.com/datasets/bravehart101/sample-supermarket-dataset)

---

## Resumen Ejecutivo

### Resumen de Hallazgos

![Page 1 - Executive Overview](visualizations/Superstore_Dashboard-1.png)

El análisis revela que la **estrategia de descuentos es el principal impulsor de la erosión de márgenes** en Superstore. Aunque Tecnología lidera tanto en ingresos ($836K) como en ganancias ($145K), la categoría de Muebles genera $742K en ingresos mientras apenas alcanza el punto de equilibrio, consecuencia directa de descuentos promedio superiores al 20% en sus subcategorías más problemáticas.

El hallazgo más crítico es la identificación de **Tables** como la subcategoría con mayores pérdidas, con una **pérdida neta de $17.7K** a pesar de generar $207K en ingresos, impulsada por un descuento promedio de 26.3%. Los pedidos con descuentos superiores al 30% generan una pérdida promedio de **$156 por pedido**, en comparación con una ganancia promedio de **$67 en pedidos sin descuento**.

Geográficamente, la **región Central es estructuralmente no rentable** en los tres segmentos de clientes (Consumer, Corporate y Home Office), lo que sugiere un problema de precios o de política de descuentos más que un problema de demanda.

**Impacto Actual en el Negocio:**
- Ingresos totales: **$2.30M**
- Ganancia total: **$286K** — un margen general de solo **12.4%**
- Pedidos con ganancia negativa: **18.7%** (1 de cada 5 pedidos pierde dinero)
- Subcategorías con pérdidas netas: **3** (Tables, Bookcases, Supplies)

---

## Metodología — Flujo de Trabajo del Análisis

Este proyecto se construyó utilizando una metodología de tres etapas que aprovecha Python, SQL y Power BI. El proceso comenzó con la limpieza de datos y el Análisis Exploratorio de Datos (EDA) en Python, donde el conjunto de datos original fue estandarizado, enriquecido con métricas derivadas y explorado mediante seis visualizaciones. En la segunda etapa, los datos limpios se cargaron en una base de datos SQLite y se analizaron mediante siete consultas SQL para identificar el desempeño por categoría, región, descuento y segmento. Finalmente, estos hallazgos se transformaron en un dashboard interactivo de cuatro páginas en Power BI, permitiendo a los interesados filtrar por categoría, región y segmento en todas las vistas.

---

## Hallazgos Clave

### 1. La Política de Descuentos Está Destruyendo los Márgenes

![Discount and Sub-Category Analysis](visualizations/Superstore_Dashboard-4.png)

Los descuentos superiores al 30% son categóricamente no rentables. El análisis muestra un punto de inflexión claro aproximadamente en un **20% de descuento**, a partir del cual el pedido promedio pasa de ser rentable a generar pérdidas. Los pedidos sin descuento generan en promedio **$67 de ganancia**; los pedidos con descuentos superiores al 50% generan en promedio **-$105**, una diferencia de $172 por pedido. Los datos sugieren firmemente que los umbrales actuales de autorización de descuentos deben revisarse.

---

### 2. Tecnología Lidera, Muebles Apenas Alcanzan el Punto de Equilibrio

![Sales and Profit Overview](visualizations/02_overview.png)

Entre las tres categorías de productos, Tecnología es claramente el principal impulsor de ganancias, generando un **margen promedio de 15.61%** sobre $836K en ingresos, liderado por Copiers ($55K de ganancia, 31.72% de margen) y Phones ($44K de ganancia). Office Supplies presenta un desempeño sólido a gran escala. Muebles, a pesar de ser la segunda categoría con mayores ingresos con $742K, entrega un margen de solo **3.9%** (prácticamente una categoría de equilibrio). El gráfico de dispersión de ganancia versus ventas por pedido revela que los pedidos de Muebles se concentran de manera desproporcionada por debajo de la línea de ganancia cero, confirmando que el volumen no se está traduciendo en valor.

---

### 3. La Región Central es Estructuralmente No Rentable

![Page 2 - Regional Analysis](visualizations/Superstore_Dashboard-2.png)

El desglose regional revela una marcada división geográfica. West ($108K de ganancia) y East ($92K de ganancia) generan la mayor parte de la rentabilidad, mientras que Central es la única región con una **pérdida neta de -$39K** y un **margen promedio negativo de -10.38%**. De manera crítica, este bajo desempeño no se concentra en un único segmento de clientes: Consumer, Corporate y Home Office son todos no rentables en Central, descartando una explicación basada en la mezcla de segmentos. Esto apunta a un problema sistémico.

---

### 4. El Desempeño de las Subcategorías Varía Drásticamente

![Page 3 - Product Performance](visualizations/Superstore_Dashboard-3.png)

A nivel de subcategoría, tres subcategorías presentan ganancias totales negativas: Tables (-$17.7K), Bookcases (-$3.5K) y Supplies (-$1.2K). Notablemente, Binders genera $203K en ingresos, siendo la cuarta subcategoría con mayores ingresos, pero registra un **margen promedio de -19.9%**, lo que significa que cada venta de Binders pierde dinero en promedio. La correlación entre altos descuentos promedio y márgenes negativos es consistente en las tres subcategorías con pérdidas.

---

### 5. Los Rangos de Descuento Revelan un Umbral Claro de Punto de Equilibrio

![Page 4 - Discount Impact](visualizations/Superstore_Dashboard-4.png)

El análisis de rangos de descuento derivado mediante SQL cuantifica el costo exacto de los descuentos. Los pedidos con 0% de descuento generan una ganancia promedio de **$67**. Esta aumenta y luego disminuye antes de volverse negativa en el rango de 21–30% (-$46). Esto crea un umbral claro y accionable: **ningún pedido debería recibir un descuento superior al 20%** sin una justificación empresarial explícita, ya que los datos muestran que este es el punto en el que la rentabilidad se invierte de manera consistente.

---

## Recomendaciones de Negocio

1. **Revisar la Política de Autorización de Descuentos**
   - Establecer un límite máximo de **20% de descuento** sin aprobación de un gerente.
   - Exigir una justificación comercial para cualquier descuento superior al 30%.
   - Impacto estimado: convertir aproximadamente 1300 pedidos actualmente no rentables en rentables.

2. **Revisar los Precios de las Subcategorías de Muebles**
   - Auditar las estructuras de costos de Tables y Bookcases: ambas generan pérdidas a gran escala.
   - Considerar la eliminación de SKU de alto volumen y bajo margen dentro de estas subcategorías.

3. **Investigación de Precios en la Región Central**
   - Realizar una auditoría de los patrones de descuento específicos de la región Central.
   - Comparar las tasas promedio de descuento de Central con las de otras regiones por subcategoría.

---

## Resumen de Hallazgos Clave

1. **Los descuentos superiores al 20% generan pérdidas de manera consistente**: el umbral de equilibrio es claro y accionable.
2. **Muebles afectan negativamente la rentabilidad general**: $741K en ingresos y solo un margen de 3.9%.
3. **Tables es la principal fuente de pérdida de ganancias**: pérdida neta de -$17.7K y descuento promedio de 26.1%.
4. **La región Central no es rentable en todos los segmentos**: es un problema estructural, no específico de un segmento.
5. **Tecnología es el motor de ganancias**: margen de 15.6%, liderado por Copiers con 31.7%.
6. **1 de cada 5 pedidos pierde dinero**: el 18.7% de todos los pedidos tiene ganancias negativas.

---

## Herramientas y Tecnologías

Python (pandas, matplotlib, seaborn): Limpieza, ingeniería de características y gráficos exploratorios
SQL (SQLite): Agregaciones, funciones de ventana y agrupación por rangos de descuento
Power BI Desktop: Dashboard interactivo de 4 páginas
Git / GitHub: Documentación del proyecto y compartición de código

---

[Volver al inicio](#retail-sales-performance-analysis-superstore-dashboard)