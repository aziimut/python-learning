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
        console.print("\n=== Учёт расходов ===")
        console.print("1 — Добавить расход")
        console.print("2 — Отчёт по категориям")
        console.print("3 — Самая затратная категория")
        console.print("0 — Выход")
        choice = input("Выберите пункт: ").strip() 
        if choice == "1":
            category = input("Категория: ").strip().lower() 
            if not category: 
                console.print("Введите название категории.", style="bold red")
                continue 
            try: 
                amount = float(input("Сумма: ").replace(",", ".")) 
                if amount < 0: 
                    console.print("Сумма не может быть отрицательной.", style="bold red")
                    continue
            except ValueError: 
                console.print("Введите сумму числом.", style="bold red")
                continue
            add_expense(data, category, amount) 
            save_data(data, FILENAME) 
            console.print("Расход добавлен.", style="bold green")
        elif choice == "2":
            show_report(data)
        elif choice == "3":
            if not data: 
                console.print("Расходов пока нет.", style="bold yellow")
                continue
            name, total_amount = biggest_category(data)  
            console.print(f"Самая затратная категория: {name} — {format_money(total_amount)}", style="bold blue")
        elif choice == "0":
            break 
        else:  
            console.print("Нет такого пункта.", style="bold red")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\nВыход. Данные сохранены.", style="bold yellow")
