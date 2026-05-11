"""Rich显示逻辑"""
from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn
from rich.panel import Panel
from rich.text import Text
from .core import LifeProgress


console = Console()


def show_progress(life: LifeProgress):
    """显示人生进度条"""
    age = life.calculate_age()
    progress = life.calculate_progress()
    remaining_days = life.calculate_remaining_days()
    color = life.get_color()
    message = life.get_message()

    # 创建标题
    title = Text("🕐 人生进度条", style="bold")

    # 创建进度条
    with Progress(
        TextColumn("[bold]{task.description}"),
        BarColumn(bar_width=40),
        TextColumn("[bold]{task.percentage:>3.1f}%"),
        console=console,
        transient=False
    ) as progress_bar:
        task = progress_bar.add_task(
            f"[{color}]人生进度",
            total=100,
            completed=progress
        )

    # 显示详细信息
    info = f"""
[bold cyan]出生日期:[/bold cyan] {life.birthdate}
[bold cyan]当前年龄:[/bold cyan] {age:.2f} 岁
[bold cyan]已过天数:[/bold cyan] {(life.today - life.birthdate).days:,} 天
[bold cyan]剩余天数:[/bold cyan] {remaining_days:,} 天
[bold cyan]进度:[/bold cyan] [{color}]{progress:.2f}%[/{color}]

[bold {color}]💡 {message}[/bold {color}]
"""

    panel = Panel(
        info,
        title="📊 统计信息",
        border_style=color,
        padding=(1, 2)
    )

    console.print()
    console.print(panel)


def show_error(message: str):
    """显示错误信息"""
    panel = Panel(
        f"[bold red]❌ {message}[/bold red]",
        title="错误",
        border_style="red",
        padding=(1, 2)
    )
    console.print(panel)
