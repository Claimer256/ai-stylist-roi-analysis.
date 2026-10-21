import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Настройки генерации (задаем случайное зерно для воспроизводимости)
np.random.seed(42)
n_users = 5000
n_sessions = 12000

# 1. Таблица Пользователей
user_ids = [f"USR_{i:05d}" for i in range(n_users)]
regions = np.random.choice(['Moscow', 'SPb', 'Kazan', 'Novosibirsk'], size=n_users, p=[0.5, 0.2, 0.15, 0.15])
segments = np.random.choice(['Premium', 'Mass-Market', 'Eco'], size=n_users, p=[0.15, 0.70, 0.15])

df_users = pd.DataFrame({
    'user_id': user_ids,
    'region': regions,
    'segment': segments,
    'reg_date': [datetime(2026, 1, 1) + timedelta(days=int(np.random.randint(0, 200))) for _ in range(n_users)]
})

# 2. Таблица Сессий (взаимодействие с ИИ-стилистом)
session_ids = [f"SES_{i:06d}" for i in range(n_sessions)]
chosen_users = np.random.choice(user_ids, size=n_sessions)
# Пользователи, кликнувшие на рекомендацию ИИ (сплит 40% на 60%)
ai_used = np.random.choice([1, 0], size=n_sessions, p=[0.4, 0.6])

df_sessions = pd.DataFrame({
    'session_id': session_ids,
    'user_id': chosen_users,
    'ai_used': ai_used,
    'session_date': [datetime(2026, 9, 1) + timedelta(days=int(np.random.randint(0, 30))) for _ in range(n_sessions)],
    'duration_sec': np.where(ai_used == 1, np.random.randint(180, 900, size=n_sessions), np.random.randint(45, 300, size=n_sessions))
})

# 3. Таблица Транзакций (Продажи)
# Допустим, 35% сессий с ИИ привели к покупке, а без ИИ — только 12% (имитируем эффект фичи)
purchase_prob = np.where(df_sessions['ai_used'] == 1, 0.35, 0.12)
is_purchased = np.random.binomial(1, purchase_prob)

df_sales = pd.DataFrame({
    'session_id': df_sessions['session_id'],
    'is_purchased': is_purchased
})
df_sales = df_sales[df_sales['is_purchased'] == 1]

# Генерируем чеки: покупки с ИИ-стилистом в среднем на 25% дороже (апсейл готового лука)
n_sales = len(df_sales)
sales_ai_status = df_sessions.set_index('session_id').loc[df_sales['session_id']]['ai_used'].values

amounts = np.where(sales_ai_status == 1, np.random.normal(5500, 1200, n_sales), np.random.normal(4100, 950, n_sales))
amounts = np.clip(amounts, 1200, 15000).astype(int) # Ограничиваем рамки чека

df_sales['transaction_id'] = [f"TRX_{i:06d}" for i in range(n_sales)]
df_sales['amount'] = amounts
df_sales['margin_pct'] = np.random.uniform(0.3, 0.55, size=n_sales)
df_sales['category'] = np.random.choice(['Apparel', 'Shoes', 'Accessories'], size=n_sales, p=[0.6, 0.25, 0.15])

# Сохраняем датасеты для импорта в BI-систему
df_users.to_csv('users.csv', index=False)
df_sessions.to_csv('sessions.csv', index=False)
df_sales[['transaction_id', 'session_id', 'amount', 'margin_pct', 'category']].to_csv('sales.csv', index=False)

print(f"Данные успешно сгенерированы! Продаж: {n_sales} из {n_sessions} сессий.")
