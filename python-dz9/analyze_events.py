import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import json

# Этап 2: Анализ данных
def analyze_data(file_path):
    print(f"Загрузка данных из {file_path}...")
    # Загружаем JSON файл
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    # Создаем DataFrame
    df = pd.DataFrame(data)
    
    # Выводим первые несколько строк для проверки
    print("Первые 5 строк данных:")
    print(df.head())
    
    # Анализируем распределение по полю 'signature'
    signature_counts = df['signature'].value_counts()
    print("\nРаспределение событий по типам (signature):")
    print(signature_counts)
    
    return df

# Этап 3: Визуализация данных
def visualize_data(df):
    print("\nСоздание визуализации...")
    plt.figure(figsize=(12, 6))
    
    # Используем Seaborn для построения графика
    sns.set_theme(style="whitegrid")
    ax = sns.countplot(data=df, y='signature', order=df['signature'].value_counts().index, palette='viridis')
    
    plt.title('Распределение типов событий информационной безопасности', fontsize=15)
    plt.xlabel('Количество событий', fontsize=12)
    plt.ylabel('Тип события (Signature)', fontsize=12)
    
    # Добавляем значения на бары
    for i in ax.containers:
        ax.bar_label(i,)
    
    plt.tight_layout()
    
    # Сохраняем график
    output_file = 'event_distribution.png'
    plt.savefig(output_file)
    print(f"График сохранен в файл: {output_file}")
    return output_file

if __name__ == "__main__":
    json_file = 'events.json'
    df_events = analyze_data(json_file)
    visualize_data(df_events)