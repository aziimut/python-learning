from money import total, biggest_category, format_money
from storage import load_data, save_data, FILENAME
from rich.console import Console
from rich.table import Table

console = Console()


def add_expense(data, category, amount): 
    if category not in data:
        data[category] = [amount]
    else:
        data[category].append(amount) 

def show_report(data):
    if not data:
        console.print("Расходов пока нет.")
        return

    table = Table(title="Расходы по категориям")
    table.add_column("Категория")
    table.add_column("Сумма", justify="right")

    grand_total = 0
    for category, amounts in data.items():
        category_total = total(amounts)
        grand_total += category_total
        table.add_row(category, format_money(category_total))

    table.add_section()
    table.add_row("Итого", format_money(grand_total), style="bold")
    console.print(table)

def main(): 
    data = load_data(FILENAME)
    while True:
        print("\n=== Учёт расходов ===")
        print("1 — Добавить расход")
        print("2 — Отчёт по категориям")
        print("3 — Самая затратная категория")
        print("0 — Выход")
        choice = input("Выберите пункт: ").strip() 
        if choice == "1":
            category = input("Категория: ").strip().lower() 
            if not category: 
                print("Введите название категории.")
                continue 
            try: 
                amount = float(input("Сумма: ").replace(",", ".")) 
                if amount < 0: 
                    print("Сумма не может быть отрицательной.")
                    continue
            except ValueError: 
                print("Введите сумму числом.")
                continue
            add_expense(data, category, amount) 
            save_data(data, FILENAME) 
            print("Расход добавлен.")
        elif choice == "2":
            show_report(data)
        elif choice == "3":
            if not data: 
                print("Расходов пока нет.")
                continue
            name, total_amount = biggest_category(data)  
            print(f"Самая затратная категория: {name} — {format_money(total_amount)}")
        elif choice == "0":
            break 
        else:  
            print("Нет такого пункта.") 

try:
    if __name__ == "__main__":
        main()
except KeyboardInterrupt:
    print("\nВыход. Данные сохранены.")
