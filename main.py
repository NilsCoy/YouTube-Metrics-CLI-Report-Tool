import argparse
from tabulate import tabulate

from scripts.utils import read_csv_files
from scripts.clickbait import ClickbaitReport

def main():
    """
    Точка входа в CLI-приложение.

    Парсит аргументы командной строки, читает CSV-файлы,
    формирует отчёт и выводит его в консоль.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=False)

    args = parser.parse_args()

    data = read_csv_files(args.files)

    report = ClickbaitReport(data)
    result = report.generate()

    print(tabulate(result, headers="keys", tablefmt="grid", showindex=False))

    if args.report:
        output_file = f"{args.report}.csv"
        result.to_csv(output_file, index=False)
        print(f"\nОтчёт сохранен в файл: {output_file}")

if __name__ == "__main__":
    main()