"""Reference pattern: Fixed-budget TDMA context frame slicer for 8GB VRAM workers."""
from dataclasses import dataclass

@dataclass
class FrameBudget:
    max_tokens: int = 4096
    system_reserve: int = 512
    output_reserve: int = 1024

    def allocate(self, chunks: list[str]) -> list[str]:
        limit = self.max_tokens - self.system_reserve - self.output_reserve
        selected, used = [], 0
        for chunk in chunks:
            est = max(1, len(chunk) // 4)
            if used + est > limit:
                break
            selected.append(chunk)
            used += est
        return selected

if __name__ == "__main__":
    fb = FrameBudget()
    print("Allocated chunks:", len(fb.allocate(["x" * 800 for _ in range(20)])))
