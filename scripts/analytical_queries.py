import sqlite3
import pandas as pd

# 1. Подключаемся к базе данных (файл создастся автоматически в корне проекта)
conn = sqlite3.connect('fashion_tech.db')
cursor = conn.cursor()

# 2. Загружаем наши CSV файлы в таблицы SQL
pd.read_csv('data/users.csv').to_sql('users', conn, if_exists='replace', index=False)
pd.read_csv('data/sessions.csv').to_sql('sessions', conn, if_exists='replace', index=False)
pd.read_csv('data/sales.csv').to_sql('sales', conn, if_exists='replace', index=False)

print("Данные успешно импортированы в SQL-базу fashion_tech.db!\n")

# 3. Пишем SQL-запрос для расчета бизнес-метрик (Конверсия и Средний чек)
# Здесь мы используем LEFT JOIN для объединения сессий и продаж и агрегацию GROUP BY
sql_query = """
SELECT 
    s.ai_used,
    COUNT(distinct s.session_id) as total_sessions,
    COUNT(distinct sa.transaction_id) as total_orders,
    ROUND(CAST(COUNT(distinct sa.transaction_id) AS FLOAT) / COUNT(distinct s.session_id) * 100, 2) as conversion_rate_pct,
    ROUND(AVG(sa.amount), 0) as average_order_value_rub
FROM sessions s
LEFT JOIN sales sa ON s.session_id = sa.session_id
GROUP BY s.ai_used;
"""

# Выполняем запрос и выводим красивый результат
df_res = pd.read_sql_query(sql_query, conn)

print("=== РЕЗУЛЬТАТЫ SQL-АНАЛИЗА ДЛЯ БИЗНЕСА ===")
for index, row in df_res.iterrows():
    group_name = "С использованием ИИ-Стилиста" if row['ai_used'] == 1 else "Без ИИ (Контрольная группа)"
    print(f"\nГруппа: {group_name}")
    print(f"  Сессий: {int(row['total_sessions'])}")
    print(f"  Заказов: {int(row['total_orders'])}")
    print(f"  Конверсия (CR): {row['conversion_rate_pct']}%")
    print(f"  Средний чек (AOV): {row['average_order_value_rub']} руб.")

conn.close()
