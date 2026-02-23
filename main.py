import argparse
import json


def update_budget(budget):
    new_money = float(input("Сколько денег хотите добавить: "))
    return new_money, budget + new_money


def load_budget_data(filepath):
    try:
        with open(filepath, 'r', encoding="utf8") as file:
            data = json.load(file)
            return data["initial_budget"], data["expenses"], data["first_budget"]
    except(FileNotFoundError, json.JSONDecodeError):
        return 0,[],0


def save_budget_details(initial_budget,  expenses, first_budget, filepath):
    budget_info = {
        "first_budget": first_budget,
        "initial_budget": initial_budget,
        "expenses": expenses
   }
    with open(filepath, 'w') as file:
        json.dump(budget_info, file, ensure_ascii=False)


def get_total_expenses(expenses):
    summ = 0
    for expense in expenses:
        summ += expense["amount"]
    return summ


def add_expense(budget, expenses):
    description = input("Укажите описание траты(на что вы хотите потратить деньги): ")
    amount = float(input("Укажите сумму которую вы потратили: "))
    if budget - amount < 0:
        print("Мы не можем добавить эту трату, так как у вас нету денег")
        return budget
    else:
        expenses.append({
            "description": description,
            "amount": amount
        })
        print(f"Добавлена трата {description}, потрачено денег {amount}.")
        return budget - amount


def show_budget_details(first_budget, budget, expenses, new_budget):
    print(f"Изначально денег было: {first_budget}")
    for expense in expenses:
        print(f"""Траты:
        {expense["description"]} - {expense["amount"]}""")
    print(f"Всего потрачено: {get_total_expenses(expenses)}")
    print(f"Добавлено к балансу: {new_budget}")
    print(f"Текущий баланс: {budget}")


def main():
    print("Добро пожаловать, здесь вы можете отслеживать ваши финансы")
    parser = argparse.ArgumentParser(description='Эта программа позволяет добавлять траты, показывать оставшиеся деньги и обновлять бюджет')
    parser.add_argument('--filepath', type=str, help='Введите имя файла в котором будут храниться ваши данные о покупках')
    args = parser.parse_args()
    initial_budget, expenses, first_budget = load_budget_data(args.filepath)
    if initial_budget == 0:
        initial_budget = float(input("Пожалуйста введите имеющееся кол-во денег: "))
        first_budget = initial_budget
    if not expenses:
        expenses = []
    budget = initial_budget
    new_budget = 0
    while True:
        answer = int(input("""Чтобы вы хотели сделать?
        1. Добавить траты
        2. Показать кол-во оставшихся денег
        3. Обновить бюджет
        4. Выйти
        Ваш выбор 1/2/3/4: 
        """))
        if answer == 1:
           budget = add_expense(budget, expenses)
        elif answer == 2:
            show_budget_details(first_budget, budget, expenses, new_budget)
        elif answer == 3:
            new_budget, budget = update_budget(budget)
        elif answer == 4:
            save_budget_details(initial_budget, expenses, first_budget, args.filepath)
            print("Спасибо что воспользовались нашим приложением!")
            break
        else:
            print("Введите одно из 4 действий.")


if __name__ == '__main__':
    main()




