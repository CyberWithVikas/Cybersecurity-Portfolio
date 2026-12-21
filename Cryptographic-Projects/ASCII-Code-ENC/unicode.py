import tkinter as tk
import unicodedata


# ============================================================
# COLORS
# ============================================================

BG = "#0b1117"
SURFACE = "#101923"

CARD = "#172535"
CARD_FOCUS = "#1b2b3d"

INPUT_BG = "#0d1722"
INPUT_FOCUS = "#122333"

SHADOW = "#05080c"

WHITE = "#edf2f7"
MUTED = "#8190a3"
DIM = "#59697c"

GREEN = "#9cff00"

ERROR = "#ff6868"


# ============================================================
# FONTS
# ============================================================

FONT_UI = "Arial"
FONT_MONO = "Consolas"


# ============================================================
# UNICODE CHARACTER ENCODER
# ============================================================

class UnicodeEncoder:

    def __init__(self, root):

        self.root = root

        # ----------------------------------------------------
        # WINDOW
        # ----------------------------------------------------

        self.root.title(
            "Unicode Character Encoder"
        )

        self.root.geometry(
            "850x820"
        )

        self.root.minsize(
            600,
            560
        )

        self.root.configure(
            bg=BG
        )

        # ----------------------------------------------------
        # STATE
        # ----------------------------------------------------

        self.updating = False

        self.entries = {}
        self.cards = {}

        # ----------------------------------------------------
        # BUILD
        # ----------------------------------------------------

        self.create_scrollable_window()

        self.build_ui()

        # ----------------------------------------------------
        # INITIAL CHARACTER
        # ----------------------------------------------------

        self.set_character("☕")

    # ========================================================
    # SCROLLABLE WINDOW
    # ========================================================

    def create_scrollable_window(self):

        container = tk.Frame(
            self.root,
            bg=BG
        )

        container.pack(
            fill="both",
            expand=True
        )

        # ----------------------------------------------------
        # CANVAS
        # ----------------------------------------------------

        self.canvas = tk.Canvas(
            container,
            bg=BG,
            highlightthickness=0,
            bd=0
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        # ----------------------------------------------------
        # SCROLLBAR
        # ----------------------------------------------------

        self.scrollbar = tk.Scrollbar(
            container,
            orient="vertical",
            command=self.canvas.yview,
            width=10,
            bg="#172434",
            troughcolor=BG,
            activebackground=GREEN,
            relief="flat",
            bd=0
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        # ----------------------------------------------------
        # MAIN FRAME
        # ----------------------------------------------------

        self.main = tk.Frame(
            self.canvas,
            bg=BG
        )

        self.window_id = self.canvas.create_window(
            (0, 0),
            window=self.main,
            anchor="nw"
        )

        # ----------------------------------------------------
        # EVENTS
        # ----------------------------------------------------

        self.main.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_scroll_frame
        )

        # ----------------------------------------------------
        # MOUSE WHEEL
        # ----------------------------------------------------

        self.canvas.bind_all(
            "<MouseWheel>",
            self.mousewheel
        )

        self.canvas.bind_all(
            "<Button-4>",
            lambda event:
            self.canvas.yview_scroll(
                -2,
                "units"
            )
        )

        self.canvas.bind_all(
            "<Button-5>",
            lambda event:
            self.canvas.yview_scroll(
                2,
                "units"
            )
        )

    # ========================================================
    # SCROLL FUNCTIONS
    # ========================================================

    def update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_scroll_frame(self, event):

        self.canvas.itemconfigure(
            self.window_id,
            width=event.width
        )

    def mousewheel(self, event):

        bbox = self.canvas.bbox("all")

        if not bbox:
            return

        canvas_height = self.canvas.winfo_height()

        content_height = (
            bbox[3] - bbox[1]
        )

        if content_height <= canvas_height:
            return

        if event.delta:

            self.canvas.yview_scroll(
                int(-event.delta / 120),
                "units"
            )

    # ========================================================
    # BUILD UI
    # ========================================================

    def build_ui(self):

        self.main.configure(
            padx=22,
            pady=18
        )

        self.create_header()

        self.create_character_section()

        self.create_navigation()

        self.create_conversion_section()

        self.create_status()

    # ========================================================
    # HEADER
    # ========================================================

    def create_header(self):

        header = tk.Frame(
            self.main,
            bg=BG
        )

        header.pack(
            fill="x",
            pady=(0, 18)
        )

        logo = tk.Label(
            header,
            text="UNICODE",
            bg=BG,
            fg=GREEN,
            font=(
                FONT_MONO,
                13,
                "bold"
            )
        )

        logo.pack(
            anchor="w"
        )

        title = tk.Label(
            header,
            text="Character Encoder",
            bg=BG,
            fg=WHITE,
            font=(
                FONT_UI,
                22,
                "bold"
            )
        )

        title.pack(
            anchor="w",
            pady=(2, 0)
        )

        subtitle = tk.Label(
            header,
            text="Convert Unicode characters between encoding formats",
            bg=BG,
            fg=MUTED,
            font=(
                FONT_UI,
                9
            )
        )

        subtitle.pack(
            anchor="w",
            pady=(3, 0)
        )

        divider = tk.Frame(
            header,
            bg="#182431",
            height=1
        )

        divider.pack(
            fill="x",
            pady=(15, 0)
        )

    # ========================================================
    # CHARACTER SECTION
    # ========================================================

    def create_character_section(self):

        section = tk.Frame(
            self.main,
            bg=BG
        )

        section.pack(
            fill="x",
            pady=(0, 12)
        )

        label = tk.Label(
            section,
            text="CHARACTER INPUT",
            bg=BG,
            fg=MUTED,
            font=(
                FONT_UI,
                9,
                "bold"
            )
        )

        label.pack(
            anchor="w",
            pady=(0, 6)
        )

        shadow = tk.Frame(
            section,
            bg=SHADOW
        )

        shadow.pack(
            fill="x",
            pady=(0, 3)
        )

        card = tk.Frame(
            shadow,
            bg=CARD
        )

        card.pack(
            fill="x"
        )

        # ----------------------------------------------------
        # LEFT
        # ----------------------------------------------------

        left = tk.Frame(
            card,
            bg=CARD
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=16,
            pady=14
        )

        small_label = tk.Label(
            left,
            text="ENTER CHARACTER",
            bg=CARD,
            fg=DIM,
            font=(
                FONT_UI,
                8,
                "bold"
            )
        )

        small_label.pack(
            anchor="w"
        )

        self.character_var = tk.StringVar()

        self.character_entry = tk.Entry(
            left,
            textvariable=self.character_var,
            bg=INPUT_BG,
            fg=GREEN,
            insertbackground=GREEN,
            selectbackground=GREEN,
            selectforeground=BG,
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=(
                FONT_MONO,
                30,
                "bold"
            ),
            justify="center"
        )

        self.character_entry.pack(
            fill="x",
            pady=(5, 0),
            ipady=7
        )

        self.character_entry.bind(
            "<KeyRelease>",
            self.character_changed
        )

        self.character_entry.bind(
            "<Up>",
            self.move_up
        )

        self.character_entry.bind(
            "<Down>",
            self.move_down
        )

        self.character_entry.bind(
            "<FocusIn>",
            lambda event:
            self.character_entry.configure(
                bg=INPUT_FOCUS
            )
        )

        self.character_entry.bind(
            "<FocusOut>",
            lambda event:
            self.character_entry.configure(
                bg=INPUT_BG
            )
        )

        # ----------------------------------------------------
        # INFORMATION
        # ----------------------------------------------------

        info = tk.Frame(
            card,
            bg=CARD,
            width=180
        )

        info.pack(
            side="right",
            fill="y",
            padx=(5, 16),
            pady=14
        )

        info.pack_propagate(
            False
        )

        tk.Label(
            info,
            text="UNICODE RANGE",
            bg=CARD,
            fg=DIM,
            font=(
                FONT_UI,
                8,
                "bold"
            )
        ).pack(
            anchor="w"
        )

        tk.Label(
            info,
            text="U+0000 — U+10FFFF",
            bg=CARD,
            fg=WHITE,
            font=(
                FONT_MONO,
                11,
                "bold"
            )
        ).pack(
            anchor="w",
            pady=(3, 7)
        )

        tk.Label(
            info,
            text="One character at a time",
            bg=CARD,
            fg=MUTED,
            font=(
                FONT_UI,
                8
            )
        ).pack(
            anchor="w"
        )

    # ========================================================
    # NAVIGATION
    # ========================================================

    def create_navigation(self):

        shadow = tk.Frame(
            self.main,
            bg=SHADOW
        )

        shadow.pack(
            fill="x",
            pady=(0, 18)
        )

        navigation = tk.Frame(
            shadow,
            bg=SURFACE
        )

        navigation.pack(
            fill="x"
        )

        icon = tk.Label(
            navigation,
            text="↑ ↓",
            bg=SURFACE,
            fg=GREEN,
            font=(
                FONT_MONO,
                10,
                "bold"
            )
        )

        icon.pack(
            side="left",
            padx=(12, 8),
            pady=8
        )

        text = tk.Label(
            navigation,
            text="Use arrow keys to move between fields",
            bg=SURFACE,
            fg=MUTED,
            font=(
                FONT_UI,
                9
            )
        )

        text.pack(
            side="left",
            pady=8
        )

    # ========================================================
    # CONVERSION SECTION
    # ========================================================

    def create_conversion_section(self):

        section = tk.Frame(
            self.main,
            bg=BG
        )

        section.pack(
            fill="x"
        )

        heading = tk.Frame(
            section,
            bg=BG
        )

        heading.pack(
            fill="x",
            pady=(0, 7)
        )

        tk.Label(
            heading,
            text="CONVERSIONS",
            bg=BG,
            fg=WHITE,
            font=(
                FONT_UI,
                11,
                "bold"
            )
        ).pack(
            side="left"
        )

        tk.Label(
            heading,
            text="LIVE",
            bg=GREEN,
            fg=BG,
            font=(
                FONT_UI,
                7,
                "bold"
            ),
            padx=6,
            pady=2
        ).pack(
            side="right"
        )

        # ----------------------------------------------------
        # GRID
        # ----------------------------------------------------

        self.card_area = tk.Frame(
            section,
            bg=BG
        )

        self.card_area.pack(
            fill="x"
        )

        self.card_area.columnconfigure(
            0,
            weight=1
        )

        self.card_area.columnconfigure(
            1,
            weight=1
        )

        # ----------------------------------------------------
        # CARDS
        # ----------------------------------------------------

        self.create_card(
            "UTF-8",
            "utf8",
            0,
            0
        )

        self.create_card(
            "UTF-16",
            "utf16",
            0,
            1
        )

        self.create_card(
            "UTF-32",
            "utf32",
            1,
            0
        )

        self.create_card(
            "DECIMAL",
            "decimal",
            1,
            1
        )

        self.create_card(
            "HEXADECIMAL",
            "hex",
            2,
            0
        )

        self.create_card(
            "BINARY",
            "binary",
            2,
            1
        )

        self.create_card(
            "UNICODE NAME",
            "name",
            3,
            0,
            2
        )

    # ========================================================
    # CARD
    # ========================================================

    def create_card(
        self,
        title,
        field_type,
        row,
        column,
        columnspan=1
    ):

        shadow = tk.Frame(
            self.card_area,
            bg=SHADOW
        )

        shadow.grid(
            row=row,
            column=column,
            columnspan=columnspan,
            sticky="ew",
            padx=4,
            pady=(4, 2)
        )

        card = tk.Frame(
            shadow,
            bg=CARD
        )

        card.pack(
            fill="both",
            expand=True,
            pady=(0, 3)
        )

        self.cards[field_type] = card

        header = tk.Frame(
            card,
            bg=CARD
        )

        header.pack(
            fill="x",
            padx=12,
            pady=(9, 5)
        )

        tk.Label(
            header,
            text=title,
            bg=CARD,
            fg=MUTED,
            font=(
                FONT_UI,
                8,
                "bold"
            )
        ).pack(
            side="left"
        )

        input_wrapper = tk.Frame(
            card,
            bg=INPUT_BG
        )

        input_wrapper.pack(
            fill="x",
            padx=12,
            pady=(0, 11)
        )

        variable = tk.StringVar()

        entry = tk.Entry(
            input_wrapper,
            textvariable=variable,
            bg=INPUT_BG,
            fg=GREEN if field_type != "name" else WHITE,
            insertbackground=GREEN,
            selectbackground=GREEN,
            selectforeground=BG,
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=(
                FONT_MONO,
                11,
                "bold"
            ),
            justify="left"
        )

        entry.pack(
            fill="x",
            padx=9,
            pady=7
        )

        self.entries[field_type] = entry

        entry.bind(
            "<KeyRelease>",
            lambda event, t=field_type:
            self.field_changed(t)
        )

        entry.bind(
            "<Up>",
            self.move_up
        )

        entry.bind(
            "<Down>",
            self.move_down
        )

        entry.bind(
            "<FocusIn>",
            lambda event, f=field_type:
            self.focus_card(
                f,
                True
            )
        )

        entry.bind(
            "<FocusOut>",
            lambda event, f=field_type:
            self.focus_card(
                f,
                False
            )
        )

    # ========================================================
    # FOCUS EFFECT
    # ========================================================

    def focus_card(
        self,
        field_type,
        focused
    ):

        card = self.cards[field_type]

        if focused:

            card.configure(
                bg=CARD_FOCUS
            )

            self.update_card_background(
                card,
                CARD_FOCUS
            )

            self.entries[field_type].configure(
                bg=INPUT_FOCUS
            )

        else:

            card.configure(
                bg=CARD
            )

            self.update_card_background(
                card,
                CARD
            )

            self.entries[field_type].configure(
                bg=INPUT_BG
            )

    # ========================================================
    # UPDATE CARD BACKGROUNDS
    # ========================================================

    def update_card_background(
        self,
        widget,
        background
    ):

        for child in widget.winfo_children():

            if child in self.entries.values():
                continue

            try:

                child.configure(
                    bg=background
                )

            except tk.TclError:

                pass

            self.update_card_background(
                child,
                background
            )

    # ========================================================
    # STATUS
    # ========================================================

    def create_status(self):

        self.status = tk.Label(
            self.main,
            text="",
            bg=BG,
            fg=ERROR,
            font=(
                FONT_UI,
                9
            ),
            anchor="w"
        )

        self.status.pack(
            fill="x",
            pady=(8, 4)
        )

    # ========================================================
    # CHARACTER CHANGED
    # ========================================================

    def character_changed(
        self,
        event=None
    ):

        if self.updating:
            return

        value = self.character_var.get()

        if value == "":
            return

        if len(value) > 1:

            value = value[-1]

            self.updating = True

            self.character_var.set(
                value
            )

            self.updating = False

        try:

            number = ord(value)

            if number > 0x10FFFF:

                raise ValueError(
                    "Character is outside Unicode range"
                )

            if 0xD800 <= number <= 0xDFFF:

                raise ValueError(
                    "Surrogate code points are not valid characters"
                )

            self.update_all(
                number,
                source="character"
            )

            self.clear_status()

        except Exception as error:

            self.show_error(
                str(error)
            )

    # ========================================================
    # FIELD CHANGED
    # ========================================================

    def field_changed(
        self,
        field_type
    ):

        if self.updating:
            return

        entry = self.entries[field_type]

        value = entry.get().strip()

        if value == "":
            return

        try:

            number = self.parse_value(
                value,
                field_type
            )

            if number < 0 or number > 0x10FFFF:

                raise ValueError(
                    "Code point must be between U+0000 and U+10FFFF"
                )

            if 0xD800 <= number <= 0xDFFF:

                raise ValueError(
                    "Surrogate code points are not valid characters"
                )

            self.update_all(
                number,
                source=field_type
            )

            self.clear_status()

        except Exception as error:

            self.show_error(
                str(error)
            )

    # ========================================================
    # PARSE VALUE
    # ========================================================

    def parse_value(
        self,
        value,
        field_type
    ):

        # ----------------------------------------------------
        # UTF-8
        # ----------------------------------------------------

        if field_type == "utf8":

            parts = (
                value
                .replace(",", " ")
                .split()
            )

            if not parts:

                raise ValueError(
                    "Invalid UTF-8 value"
                )

            try:

                data = bytes(
                    int(
                        part.replace(
                            "0x",
                            ""
                        ).replace(
                            "0X",
                            ""
                        ),
                        16
                    )
                    for part in parts
                )

                decoded = data.decode(
                    "utf-8"
                )

            except Exception:

                raise ValueError(
                    "Invalid UTF-8 sequence"
                )

            if len(decoded) != 1:

                raise ValueError(
                    "UTF-8 must represent one character"
                )

            return ord(decoded)

        # ----------------------------------------------------
        # UTF-16
        #
        # Supports:
        #
        # U+2615
        #
        # D83D DE00
        #
        # U+D83D U+DE00
        # ----------------------------------------------------

        if field_type == "utf16":

            value = (
                value
                .replace(",", " ")
                .replace("-", " ")
            )

            parts = value.split()

            if not parts:

                raise ValueError(
                    "Invalid UTF-16 value"
                )

            try:

                # Remove U+ / 0x prefixes
                cleaned = []

                for part in parts:

                    part = (
                        part
                        .replace(
                            "U+",
                            ""
                        )
                        .replace(
                            "u+",
                            ""
                        )
                        .replace(
                            "0x",
                            ""
                        )
                        .replace(
                            "0X",
                            ""
                        )
                    )

                    cleaned.append(
                        int(
                            part,
                            16
                        )
                    )

                # ------------------------------------------------
                # Single UTF-16 code unit
                # ------------------------------------------------

                if len(cleaned) == 1:

                    unit = cleaned[0]

                    if unit > 0xFFFF:

                        raise ValueError

                    # A standalone surrogate is not a valid
                    # Unicode scalar value.
                    if (
                        0xD800 <= unit <= 0xDFFF
                    ):

                        raise ValueError(
                            "Incomplete UTF-16 surrogate pair"
                        )

                    return unit

                # ------------------------------------------------
                # UTF-16 surrogate pair
                # ------------------------------------------------

                if len(cleaned) == 2:

                    high = cleaned[0]
                    low = cleaned[1]

                    if not (
                        0xD800 <= high <= 0xDBFF
                    ):

                        raise ValueError

                    if not (
                        0xDC00 <= low <= 0xDFFF
                    ):

                        raise ValueError

                    # Unicode UTF-16 surrogate formula
                    number = (
                        0x10000
                        + (
                            (high - 0xD800)
                            << 10
                        )
                        + (
                            low - 0xDC00
                        )
                    )

                    return number

            except ValueError:

                raise ValueError(
                    "Invalid UTF-16 sequence"
                )

        # ----------------------------------------------------
        # UTF-32
        # ----------------------------------------------------

        if field_type == "utf32":

            value = value.strip()

            if value.upper().startswith("U+"):

                value = value[2:]

            try:

                return int(
                    value,
                    16
                )

            except ValueError:

                raise ValueError(
                    "Invalid UTF-32 value"
                )

        # ----------------------------------------------------
        # DECIMAL
        # ----------------------------------------------------

        if field_type == "decimal":

            try:

                return int(
                    value,
                    10
                )

            except ValueError:

                raise ValueError(
                    "Invalid decimal value"
                )

        # ----------------------------------------------------
        # HEXADECIMAL
        # ----------------------------------------------------

        if field_type == "hex":

            parts = value.split()

            # Four-byte hexadecimal representation
            #
            # 00 00 26 15
            #

            if len(parts) == 4:

                try:

                    byte_values = [
                        int(
                            part,
                            16
                        )
                        for part in parts
                    ]

                    if any(
                        byte < 0 or byte > 255
                        for byte in byte_values
                    ):
                        raise ValueError

                    return int.from_bytes(
                        bytes(byte_values),
                        "big"
                    )

                except ValueError:

                    raise ValueError(
                        "Invalid hexadecimal value"
                    )

            value = (
                value
                .replace(
                    "0x",
                    ""
                )
                .replace(
                    "0X",
                    ""
                )
            )

            if value.upper().startswith("U+"):

                value = value[2:]

            try:

                return int(
                    value,
                    16
                )

            except ValueError:

                raise ValueError(
                    "Invalid hexadecimal value"
                )

        # ----------------------------------------------------
        # BINARY
        # ----------------------------------------------------

        if field_type == "binary":

            value = value.replace(
                " ",
                ""
            )

            if value.startswith(
                "0b"
            ):

                value = value[2:]

            try:

                return int(
                    value,
                    2
                )

            except ValueError:

                raise ValueError(
                    "Invalid binary value"
                )

        # ----------------------------------------------------
        # UNICODE NAME
        # ----------------------------------------------------

        if field_type == "name":

            value = value.strip()

            prefix = (
                "UNICODE CHARACTER U+"
            )

            if value.upper().startswith(
                prefix
            ):

                hex_value = value[
                    len(prefix):
                ]

                try:

                    return int(
                        hex_value,
                        16
                    )

                except ValueError:

                    raise ValueError(
                        "Invalid Unicode character code"
                    )

            try:

                character = unicodedata.lookup(
                    value.upper()
                )

                return ord(
                    character
                )

            except KeyError:

                raise ValueError(
                    "Unknown Unicode character name"
                )

        raise ValueError(
            "Invalid input"
        )

    # ========================================================
    # UTF-16 FORMATTER
    # ========================================================

    def format_utf16(
        self,
        number
    ):

        # ----------------------------------------------------
        # BMP
        #
        # Example:
        # ☕ -> U+2615
        # ----------------------------------------------------

        if number <= 0xFFFF:

            return f"U+{number:04X}"

        # ----------------------------------------------------
        # SUPPLEMENTARY PLANES
        #
        # Example:
        # 😀 U+1F600
        #
        # UTF-16:
        # D83D DE00
        # ----------------------------------------------------

        number -= 0x10000

        high = (
            0xD800
            + (number >> 10)
        )

        low = (
            0xDC00
            + (number & 0x3FF)
        )

        return (
            f"{high:04X} {low:04X}"
        )

    # ========================================================
    # UPDATE ALL
    # ========================================================

    def update_all(
        self,
        number,
        source=None
    ):

        character = chr(number)

        # ----------------------------------------------------
        # UTF-8
        # ----------------------------------------------------

        utf8_value = " ".join(
            f"0x{byte:02X}"
            for byte in character.encode(
                "utf-8"
            )
        )

        # ----------------------------------------------------
        # UTF-16
        # ----------------------------------------------------

        utf16_value = self.format_utf16(
            number
        )

        # ----------------------------------------------------
        # UTF-32
        # ----------------------------------------------------

        utf32_value = (
            f"U+{number:08X}"
        )

        # ----------------------------------------------------
        # DECIMAL
        # ----------------------------------------------------

        decimal_value = str(
            number
        )

        # ----------------------------------------------------
        # HEXADECIMAL
        # ----------------------------------------------------

        hex_bytes = number.to_bytes(
            4,
            "big"
        )

        hexadecimal_value = " ".join(
            f"{byte:02X}"
            for byte in hex_bytes
        )

        # ----------------------------------------------------
        # BINARY
        # ----------------------------------------------------

        binary_raw = format(
            number,
            "032b"
        )

        binary_value = " ".join(
            binary_raw[
                i:i + 4
            ]
            for i in range(
                0,
                32,
                4
            )
        )

        # ----------------------------------------------------
        # UNICODE NAME
        # ----------------------------------------------------

        unicode_name = (
            f"UNICODE CHARACTER U+{number:08X}"
        )

        # ----------------------------------------------------
        # VALUES
        # ----------------------------------------------------

        values = {

            "utf8":
                utf8_value,

            "utf16":
                utf16_value,

            "utf32":
                utf32_value,

            "decimal":
                decimal_value,

            "hex":
                hexadecimal_value,

            "binary":
                binary_value,

            "name":
                unicode_name
        }

        # ----------------------------------------------------
        # UPDATE
        # ----------------------------------------------------

        self.updating = True

        try:

            if source != "character":

                self.character_var.set(
                    character
                )

            for field_type, entry in self.entries.items():

                if field_type == source:
                    continue

                entry.delete(
                    0,
                    tk.END
                )

                entry.insert(
                    0,
                    values[field_type]
                )

        finally:

            self.updating = False

    # ========================================================
    # INITIAL CHARACTER
    # ========================================================

    def set_character(
        self,
        character
    ):

        number = ord(
            character
        )

        self.updating = True

        try:

            self.character_var.set(
                character
            )

        finally:

            self.updating = False

        self.update_all(
            number
        )

    # ========================================================
    # STATUS
    # ========================================================

    def show_error(
        self,
        message
    ):

        self.status.configure(
            text="⚠ " + message,
            fg=ERROR
        )

    def clear_status(self):

        self.status.configure(
            text=""
        )

    # ========================================================
    # KEYBOARD NAVIGATION
    # ========================================================

    def get_navigation_widgets(self):

        return [

            self.character_entry,

            self.entries["utf8"],

            self.entries["utf16"],

            self.entries["utf32"],

            self.entries["decimal"],

            self.entries["hex"],

            self.entries["binary"],

            self.entries["name"]
        ]

    # ========================================================
    # MOVE UP
    # ========================================================

    def move_up(
        self,
        event
    ):

        widgets = self.get_navigation_widgets()

        try:

            index = widgets.index(
                event.widget
            )

            if index > 0:

                previous = widgets[
                    index - 1
                ]

                previous.focus_set()

                previous.selection_range(
                    0,
                    tk.END
                )

        except ValueError:

            pass

        return "break"

    # ========================================================
    # MOVE DOWN
    # ========================================================

    def move_down(
        self,
        event
    ):

        widgets = self.get_navigation_widgets()

        try:

            index = widgets.index(
                event.widget
            )

            if index < len(widgets) - 1:

                next_widget = widgets[
                    index + 1
                ]

                next_widget.focus_set()

                next_widget.selection_range(
                    0,
                    tk.END
                )

        except ValueError:

            pass

        return "break"


# ============================================================
# START
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = UnicodeEncoder(
        root
    )

    root.mainloop()