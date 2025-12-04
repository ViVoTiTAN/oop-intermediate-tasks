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
        print(f"\n--- Comparing Size: {self.model} vs {other_display.model} ---")
        if self.size_area > other_display.size_area:
            print(f"The {self.model} ({self.width}x{self.height} pixels) is BIGGER than the {other_display.model} ({other_display.width}x{other_display.height} pixels).")
        elif self.size_area < other_display.size_area:
            print(f"The {self.model} ({self.width}x{self.height} pixels) is SMALLER than the {other_display.model} ({other_display.width}x{other_display.height} pixels).")
        else:
            print(f"The {self.model} and {other_display.model} have the SAME size ({self.width}x{self.height} pixels).")

    def compareSharpness(self, other_display: 'Display') -> None:
        print(f"\n--- Comparing Sharpness: {self.model} vs {other_display.model} ---")
        if self.ppi > other_display.ppi:
            print(f"The {self.model} (PPI: {self.ppi:.2f}) is SHARPER than the {other_display.model} (PPI: {other_display.ppi:.2f}).")
        elif self.ppi < other_display.ppi:
            print(f"The {self.model} (PPI: {self.ppi:.2f}) is LESS SHARP than the {other_display.model} (PPI: {other_display.ppi:.2f}).")
        else:
            print(f"The {self.model} and {other_display.model} have the SAME sharpness (PPI: {self.ppi:.2f}).")

    def compareWithMonitor(self, other_display: 'Display') -> None:
        print(f"\n*** Full Comparison: {self.model} and {other_display.model} ***")
        self.compareSize(other_display)
        self.compareSharpness(other_display)
        print("------------------------------------------------------------------")

if __name__ == "__main__":
    print("## Running Task 1: Objects & Object Interaction ##")

    display1 = Display(width=1920, height=1080, ppi=81.59, model="Standard FHD")
    display2 = Display(width=2560, height=1440, ppi=108.79, model="QHD Sharper")
    display3 = Display(width=3840, height=2160, ppi=163.18, model="4K Pro")

    display1.compareWithMonitor(display2)
    display2.compareWithMonitor(display3)
    display1.compareSize(display3)