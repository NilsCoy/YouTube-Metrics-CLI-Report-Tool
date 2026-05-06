import argparse
from tabulate import tabulate

from scripts.utils import read_csv_files
from scripts.clickbait import ClickbaitReport

REPORTS = {
    "clickbait": ClickbaitReport,
}

def main():
    """
    Точка входа в CLI-приложение.

    Парсит аргументы командной строки, читает CSV-файлы,
    формирует отчёт и выводит его в консоль.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)
    parser.add_argument("--export", required=False)

    args = parser.parse_args()

    data = read_csv_files(args.files)

    report_class = REPORTS.get(args.report)
    if not report_class:
        raise ValueError(f"Unknown report: {args.report}")

    report = report_class(data)
    result = report.generate()

    print(tabulate(result, headers="keys", tablefmt="grid", showindex=False))

    if args.export:
        output_file = f"{args.export}.csv"
        result.to_csv(output_file, index=False)
        print(f"\nОтчёт сохранен в файл: {output_file}")

if __name__ == "__main__":
    main()