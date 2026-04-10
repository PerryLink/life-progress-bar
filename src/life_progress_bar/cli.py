"""命令行接口"""
import click
from .core import LifeProgress, parse_date
from .display import show_progress, show_error, console


@click.command()
@click.option(
    "--birthdate",
    "-b",
    help="你的出生日期 (格式: YYYY-MM-DD)",
    metavar="DATE"
)
@click.version_option()
def main(birthdate):
    """
    人生进度条 - 用可视化的方式感知时间流逝

    示例:
        life-progress-bar --birthdate 1990-01-01
        life-progress-bar -b 1990/01/01
    """
    # 如果没有提供出生日期,交互式输入
    if not birthdate:
        console.print("[bold cyan]👋 欢迎使用人生进度条![/bold cyan]\n")
        birthdate = click.prompt("请输入你的出生日期 (格式: YYYY-MM-DD)", type=str)

    # 解析日期
    birth_date, error = parse_date(birthdate)
    if error:
        show_error(error)
        raise click.Abort()

    # 创建进度计算器
    life = LifeProgress(birth_date)

    # 验证日期
    valid, error = life.validate()
    if not valid:
        show_error(error)
        raise click.Abort()

    # 显示进度
    show_progress(life)


if __name__ == "__main__":
    main()
