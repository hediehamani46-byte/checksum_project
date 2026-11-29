import tkinter as tk
from tkinter import ttk, messagebox


class ChecksumApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Checksum")
        self.root.geometry("680x440")
        self.root.minsize(600, 400)
        self.root.configure(bg="#DDE1EE")

        self._setup_styles()
        self._build_ui()

    def _setup_styles(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Title.TLabel",
            font=("Vazirmatn", 16, "bold"),
            background="#0D7579",
            foreground="#FFFFFF",
        )
        style.configure(
            "Card.TFrame",
            background="#FFFFFF",
            relief="flat",
        )
        style.configure(
            "Section.TLabel",
            font=("Vazirmatn", 11, "bold"),
            background="#FFFFFF",
            foreground="#0F172A",
        )
        style.configure(
            "Primary.TButton",
            font=("Vazirmatn", 10, "bold"),
            padding=(14, 8),
            background="#0D7579",
            foreground="#FFFFFF",
            borderwidth=0,
        )
        style.map("Primary.TButton", background=[("active", "#47C3C7")])

        style.configure(
            "Secondary.TButton",
            font=("Vazirmatn", 10),
            padding=(12, 7),
            background="#E2E8F0",
            foreground="#1E293B",
            borderwidth=0,
        )
        style.map("Secondary.TButton", background=[("active", "#CBD5E1")])

    def _build_ui(self):
        # هدر برنامه
        header = tk.Frame(self.root, bg="#A1D6DA", padx=20, pady=14)
        header.pack(fill="x")

        ttk.Label(header, text="Checksum", style="Title.TLabel").pack(anchor="e")

        # کانتینر اصلی
        main = tk.Frame(self.root, bg="#F3F5F9", padx=18, pady=14)
        main.pack(fill="both", expand=True)

        # کارت ۱: ورودی ۱۶ بیتی
        card_in = ttk.Frame(main, style="Card.TFrame", padding=16)
        card_in.pack(fill="x", pady=(0, 12))

        top_row = tk.Frame(card_in, bg="#FFFFFF")
        top_row.pack(fill="x")

        ttk.Label(
            top_row,
            text=" Binary data input ( 16 bits)",
            style="Section.TLabel",
        ).pack(side="right")

        self.count_label = tk.Label(
            top_row,
            text="0 / 16 Bit",
            font=("Consolas", 10, "bold"),
            bg="#C7DFEC",
            fg="#AA0F58",
            padx=8,
            pady=2,
        )
        self.count_label.pack(side="left")

        vcmd = (self.root.register(self._validate_binary), "%P")
        self.entry_16bit = tk.Entry(
            card_in,
            font=("Consolas", 15, "bold"),
            justify="center",
            bg="#F8FAFC",
            fg="#0F172A",
            insertbackground="#59D17D",
            relief="solid",
            bd=1,
            validate="key",
            validatecommand=vcmd,
        )
        self.entry_16bit.pack(fill="x", pady=(10, 10), ipady=6)
        self.entry_16bit.bind("<KeyRelease>", self._update_bit_counter)

        ctrl_row = tk.Frame(card_in, bg="#FFFFFF")
        ctrl_row.pack(fill="x", pady=(4, 0))

        ttk.Button(
            ctrl_row,
            text="Delete",
            style="Secondary.TButton",
            command=self._clear_all,
        ).pack(side="left", padx=8)
        ttk.Button(
            ctrl_row,
            text="Random sample",
            style="Secondary.TButton",
            command=self._fill_sample,
        ).pack(side="left", padx=8)
        ttk.Button(
            ctrl_row,
            text=" computing checksum ",
            style="Primary.TButton",
            command=self._run_checksum,
        ).pack(side="left", padx=8)

        # کارت ۲: بسته در سمت گیرنده
        card_rx = ttk.Frame(main, style="Card.TFrame", padding=16)
        card_rx.pack(fill="x", pady=(0, 12))

        ttk.Label(
            card_rx,
            text="Received packet",
            style="Section.TLabel",
        ).pack(anchor="w")

        self.rx_entry = tk.Entry(
            card_rx,
            font=("Consolas", 12),
            justify="center",
            bg="#F8FAFC",
            fg="#0F172A",
            relief="solid",
            bd=1,
        )
        self.rx_entry.pack(fill="x", pady=(8, 8), ipady=5)

        rx_btns = tk.Frame(card_rx, bg="#FFFFFF")
        rx_btns.pack(fill="x")

        ttk.Button(
            rx_btns,
            text="Flip random bit",
            style="Secondary.TButton",
            command=self._flip_random_bit,
        ).pack(side="right", padx=6)

        ttk.Button(
            rx_btns,
            text="Verify receiver",
            style="Primary.TButton",
            command=self._verify_receiver,
        ).pack(side="left", padx=6)

        # کارت ۳: وضعیت چک‌سام
        card_status = ttk.Frame(main, style="Card.TFrame", padding=16)
        card_status.pack(fill="both", expand=True)

        ttk.Label(
            card_status,
            text="Checksum status",
            style="Section.TLabel",
        ).pack(anchor="w")

        self.status_label = tk.Label(
            card_status,
            text="Waiting for input",
            font=("Vazirmatn", 13, "bold"),
            bg="#E2E8F0",
            fg="#334155",
            pady=14,
        )
        self.status_label.pack(fill="x", pady=(10, 0))

    def _validate_binary(self, proposed: str) -> bool:
        if len(proposed) > 16:
            return False
        return all(ch in ("0", "1") for ch in proposed)

    def _update_bit_counter(self, _event=None):
        n = len(self.entry_16bit.get())
        self.count_label.config(text=f"{n} / 16 Bit")

    def _fill_sample(self):
        sample = "1011001110100101"
        self.entry_16bit.delete(0, tk.END)
        self.entry_16bit.insert(0, sample)
        self._update_bit_counter()
        self._run_checksum()

    def _clear_all(self):
        self.entry_16bit.delete(0, tk.END)
        self.rx_entry.delete(0, tk.END)
        self._update_bit_counter()
        self.status_label.config(
            text="Waiting for input",
            bg="#E2E8F0",
            fg="#334155",
        )

    @staticmethod
    def _ones_complement_add(a: str, b: str) -> str:
        width = len(a)
        total = int(a, 2) + int(b, 2)

        while total >= (1 << width):
            carry = total >> width
            rem = total & ((1 << width) - 1)
            total = rem + carry

        return f"{total:0{width}b}"

    @staticmethod
    def _ones_complement_invert(bits: str) -> str:
        return "".join("1" if b == "0" else "0" for b in bits)

    def _run_checksum(self):
        data = self.entry_16bit.get().strip()
        if not all(ch in ("0", "1") for ch in data):
            messagebox.showwarning(
                "Invalid input",
                "Digits must only be 0 and 1.",
            )
            return

        if len(data) != 16:
            messagebox.showwarning(
                "Incomplete input",
                "Please enter a 16-bit binary number containing only 0 and 1.",
            )
            return

        checksum = self._ones_complement_invert(data)
        transmitted = data + checksum

        self.rx_entry.delete(0, tk.END)
        self.rx_entry.insert(0, transmitted)
        self._verify_receiver()

    def _flip_random_bit(self):
        import random

        rx = self.rx_entry.get().strip()
        if not rx or not all(c in "01" for c in rx):
            messagebox.showwarning(
                "Invalid packet",
                "Compute the checksum first to generate the transmitted packet.",
            )
            return

        idx = random.randrange(len(rx))
        flipped_bit = "1" if rx[idx] == "0" else "0"
        new_rx = rx[:idx] + flipped_bit + rx[idx + 1 :]

        self.rx_entry.delete(0, tk.END)
        self.rx_entry.insert(0, new_rx)
        self._verify_receiver()

    def _verify_receiver(self):
        data = self.entry_16bit.get().strip()
        rx = self.rx_entry.get().strip()
        if len(data) != 16 or not rx or not all(c in "01" for c in rx):
            return

        width = len(data)
        if len(rx) < width * 2:
            rx = rx.ljust(width * 2, "0")

        part1 = rx[:width]
        part2 = rx[width : width * 2]
        acc = self._ones_complement_add(part1, part2)
        final_inv = self._ones_complement_invert(acc)
        checksum_occurred = any(bit == "1" for bit in final_inv)

        if checksum_occurred:
            self.status_label.config(
                text="Checksum occurred",
                bg="#FEE2E2",
                fg="#991B1B",
            )
        else:
            self.status_label.config(
                text="Checksum did not occur",
                bg="#DCFCE7",
                fg="#166534",
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = ChecksumApp(root)
    root.mainloop()