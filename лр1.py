import pandas as pd

df = pd.read_csv('ncr_ride_bookings.csv')

print("=" * 80)
print("шаг 1: загрузка и первоначальный просмотр данных")
print("=" * 80)

print("первые 5 записей таблицы:")
print(df.head())
print("\n" + "="*80 + "\n")

print("общая информация о данных:")
print(df.info())
print("\n" + "="*80 + "\n")

print("статистика по числовым полям:")
print(df.describe())
print("\n" + "="*80 + "\n")

print(f"размер таблицы: {df.shape}")
print(f"всего строк: {df.shape[0]}")
print(f"всего столбцов: {df.shape[1]}")

print("\n" + "=" * 80)
print("шаг 3: выборка и фильтрация данных")
print("=" * 80)

print("список всех столбцов в данных:")
print(df.columns.tolist())
print("\n" + "-" * 40)

if 'Date' in df.columns and 'Time' in df.columns:
    df['booking_datetime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])
    print("столбец booking_datetime успешно добавлен")
else:
    print("столбцы Date и/или Time отсутствуют в данных")

print("\n1. столбцы Booking ID, booking_datetime, Booking Status, Vehicle Type, Payment Method:")
try:
    selected_columns = df[['Booking ID', 'booking_datetime', 'Booking Status', 'Vehicle Type', 'Payment Method']]
    print(selected_columns.head())
except KeyError as e:
    print(f"ошибка: столбец {e} не найден")
print("\n" + "-" * 40)

print("\n2. бронирования со статусом 'Cancelled by Driver':")
try:
    cancelled_by_driver = df[df['Booking Status'] == 'Cancelled by Driver']
    print(cancelled_by_driver)
    print(f"найдено записей: {len(cancelled_by_driver)}")
except KeyError:
    print("столбец 'Booking Status' отсутствует в данных")
print("\n" + "-" * 40)

print("\n3. бронирования с типом транспорта 'Auto' и стоимостью больше 500:")
try:
    auto_high_value = df[(df['Vehicle Type'] == 'Auto') & (df['Booking Value'] > 500)]
    print(auto_high_value)
    print(f"найдено записей: {len(auto_high_value)}")
except KeyError as e:
    print(f"ошибка: столбец {e} не найден")
print("\n" + "-" * 40)

print("\n4. бронирования за март 2024 года:")
try:
    march_2024 = df[(df['booking_datetime'] >= '2024-03-01') & (df['booking_datetime'] <= '2024-03-31')]
    print(march_2024)
    print(f"найдено записей: {len(march_2024)}")
except KeyError:
    print("столбец 'booking_datetime' отсутствует в данных")

print("\n" + "=" * 80)
print("дополнительная информация:")
print("=" * 80)

try:
    print("\nуникальные статусы бронирований:")
    print(df['Booking Status'].value_counts())
except KeyError:
    print("столбец 'Booking Status' не найден")

try:
    print("\nуникальные типы транспорта:")
    print(df['Vehicle Type'].value_counts())
except KeyError:
    print("столбец 'Vehicle Type' не найден")

try:
    print("\nспособы оплаты:")
    print(df['Payment Method'].value_counts())
except KeyError:
    print("столбец 'Payment Method' не найден")

print("\n" + "=" * 80)
print("информация о пропущенных значениях:")
print("=" * 80)
print(df.isnull().sum())