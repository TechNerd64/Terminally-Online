from rich.console import Console
from rich.text import Text

console = Console()

text = Text()
text.append("RED ", style="rgb(255,0,0)")
text.append("GREEN ", style="rgb(0,255,0)")
text.append("BLUE", style="rgb(0,100,255)")

console.print(text)
print("Color system:", console.color_system)