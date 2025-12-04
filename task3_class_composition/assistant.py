from typing import List, Optional


class Display:
    def __init__(self, width: int, height: int, ppi: float, model: str):
        self.width = width
        self.height = height
        self.ppi = ppi
        self.model = model

    @property
    def size_area(self) -> int:
        return self.width * self.height

    def compareSize(self, other_display: 'Display') -> None:
        if self.size_area > other_display.size_area:
            print(f"  > Size: The {self.model} is BIGGER.")
        elif self.size_area < other_display.size_area:
            print(f"  > Size: The {self.model} is SMALLER.")
        else:
            print(f"  > Size: The {self.model} and {other_display.model} have the SAME size.")

    def compareSharpness(self, other_display: 'Display') -> None:
        if self.ppi > other_display.ppi:
            print(f"  > Sharpness: The {self.model} is SHARPER.")
        elif self.ppi < other_display.ppi:
            print(f"  > Sharpness: The {self.model} is LESS SHARP.")
        else:
            print(f"  > Sharpness: The {self.model} and {other_display.model} have the SAME sharpness.")

    def compareWithMonitor(self, other_display: 'Display') -> None:
        print(f"\n*** Full Comparison: {self.model} and {other_display.model} ***")
        self.compareSize(other_display)
        self.compareSharpness(other_display)
        print("------------------------------------------------------------------")


class Assistant:
    def __init__(self, assistant_name: str):
        self.assistantName = assistant_name
        self.assignedDisplays: List[Display] = []

    def assignDisplay(self, d: Display) -> None:
        self.assignedDisplays.append(d)
        print(f"-> {self.assistantName} assigned new monitor: {d.model}")

    def assist(self) -> None:
        print(f"\n{self.assistantName} is assisting with monitor comparison...")
        if len(self.assignedDisplays) < 2:
            print("Assistant needs at least two monitors to perform a comparison.")
            return

        for i in range(len(self.assignedDisplays) - 1):
            current = self.assignedDisplays[i]
            next_one = self.assignedDisplays[i + 1]

            current.compareWithMonitor(next_one)

        print(f"Comparison sequence completed by {self.assistantName}.")

    def buyDisplay(self, d: Display) -> Optional[Display]:
        if d in self.assignedDisplays:
            self.assignedDisplays.remove(d)
            print(f"Purchased the {d.model}. Removing from list.")
            return d
        else:
            print(f"Error: {d.model} not found in assigned displays.")
            return None


if __name__ == "__main__":
    print("## Running Task 3: Class Composition ##")

    displayA = Display(1920, 1080, 81.59, "Standard FHD")
    displayB = Display(2560, 1440, 108.79, "QHD Sharper")
    displayC = Display(3840, 2160, 163.18, "4K Pro")
    displayD = Display(1280, 720, 72.88, "HD Budget")

    monitor_assistant = Assistant("MonitorPro")

    monitor_assistant.assignDisplay(displayA)
    monitor_assistant.assignDisplay(displayB)
    monitor_assistant.assignDisplay(displayC)
    monitor_assistant.assignDisplay(displayD)

    monitor_assistant.assist()

    purchased_monitor = monitor_assistant.buyDisplay(displayB)
    if purchased_monitor:
        print(f"Purchased monitor details: Model={purchased_monitor.model}, PPI={purchased_monitor.ppi}")

    print("\nMonitors remaining in the assistant's list:")
    for d in monitor_assistant.assignedDisplays:
        print(f"- {d.model}")