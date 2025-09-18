import pandas as pd

df = pd.read_csv('ncr_ride_bookings.csv')

print("=" * 60)
print("статистический обзор данных")
print("=" * 60)

print("\nобщая информация о данных:")
print(f"количество строк: {df.shape[0]}")
print(f"количество столбцов: {df.shape[1]}")
print("\n" + "-" * 40)

print("\nстатистика числовых показателей:")
print(df.describe())
print("\n" + "-" * 40)

print("\nпропущенные значения по столбцам:")
missing_values = df.isnull().sum()
print(missing_values)
print("\n" + "-" * 40)

print("\nуникальные значения в категориальных столбцах:")

if 'Booking Status' in df.columns:
    print(f"\nстатусы бронирования:")
    print(df['Booking Status'].value_counts())
    print(f"всего уникальных статусов: {df['Booking Status'].nunique()}")
else:
    print("столбец 'Booking Status' не найден")

if 'Vehicle Type' in df.columns:
    print(f"\nтипы транспорта:")
    print(df['Vehicle Type'].value_counts())
    print(f"всего уникальных типов: {df['Vehicle Type'].nunique()}")
else:
    print("столбец 'Vehicle Type' не найден")

categorical_columns = df.select_dtypes(include=['object']).columns
print(f"\nвсе категориальные столбцы: {list(categorical_columns)}")

print("\n" + "=" * 60)
print("анализ завершен")
print("=" * 60)