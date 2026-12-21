import tkinter as tk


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
# ASCII ENCODER
# ============================================================

class ASCIIEncoder:

    def __init__(self, root):

        self.root = root

        # ----------------------------------------------------
        # WINDOW
        # ----------------------------------------------------

        self.root.title(
            "ASCII Character Encoder"
        )

        self.root.geometry(
            "820x720"
        )

        self.root.minsize(
            560,
            500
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

        self.set_character("B")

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

        # Mouse wheel
        self.canvas.bind_all(
            "<MouseWheel>",
            self.mousewheel
        )

        # Linux mouse wheel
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

        # Don't scroll if everything fits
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

        # ----------------------------------------------------
        # LOGO
        # ----------------------------------------------------

        logo = tk.Label(
            header,
            text="ASCII",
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

        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # SUBTITLE
        # ----------------------------------------------------

        subtitle = tk.Label(
            header,
            text="Convert characters between ASCII number formats",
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

        # ----------------------------------------------------
        # DIVIDER
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # SECTION LABEL
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # SHADOW
        # ----------------------------------------------------

        shadow = tk.Frame(
            section,
            bg=SHADOW
        )

        shadow.pack(
            fill="x",
            pady=(0, 3)
        )

        # ----------------------------------------------------
        # CHARACTER CARD
        # ----------------------------------------------------

        card = tk.Frame(
            shadow,
            bg=CARD
        )

        card.pack(
            fill="x"
        )

        # ----------------------------------------------------
        # LEFT AREA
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

        # ----------------------------------------------------
        # CHARACTER VARIABLE
        # ----------------------------------------------------

        self.character_var = tk.StringVar()

        # ----------------------------------------------------
        # CHARACTER INPUT
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # CHARACTER EVENTS
        # ----------------------------------------------------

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
        # RIGHT INFORMATION
        # ----------------------------------------------------

        info = tk.Frame(
            card,
            bg=CARD,
            width=155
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
            text="ASCII RANGE",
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
            text="0 — 255",
            bg=CARD,
            fg=WHITE,
            font=(
                FONT_MONO,
                13,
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

        # ----------------------------------------------------
        # ARROWS
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # TEXT
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # HEADING
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # LIVE BADGE
        # ----------------------------------------------------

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
        # CARD GRID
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
            "DECIMAL",
            "decimal",
            0,
            0
        )

        self.create_card(
            "HEXADECIMAL",
            "hex",
            0,
            1
        )

        self.create_card(
            "OCTAL",
            "octal",
            1,
            0
        )

        self.create_card(
            "BINARY",
            "binary",
            1,
            1
        )

        self.create_card(
            "ASCII CHARACTER",
            "ascii",
            2,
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

        # ----------------------------------------------------
        # SHADOW
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # CARD
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # HEADER
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # INPUT WRAPPER
        # ----------------------------------------------------

        input_wrapper = tk.Frame(
            card,
            bg=INPUT_BG
        )

        input_wrapper.pack(
            fill="x",
            padx=12,
            pady=(0, 11)
        )

        # ----------------------------------------------------
        # VARIABLE
        # ----------------------------------------------------

        variable = tk.StringVar()

        # ----------------------------------------------------
        # ENTRY
        # ----------------------------------------------------

        entry = tk.Entry(
            input_wrapper,
            textvariable=variable,
            bg=INPUT_BG,
            fg=GREEN if field_type != "ascii" else WHITE,
            insertbackground=GREEN,
            selectbackground=GREEN,
            selectforeground=BG,
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=(
                FONT_MONO,
                12,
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

        # ----------------------------------------------------
        # EVENTS
        # ----------------------------------------------------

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
    # UPDATE CARD CHILD BACKGROUNDS
    # ========================================================

    def update_card_background(
        self,
        widget,
        background
    ):

        for child in widget.winfo_children():

            # Don't overwrite input background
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

        # Keep only the last character
        if len(value) > 1:

            value = value[-1]

            self.updating = True

            self.character_var.set(
                value
            )

            self.updating = False

        try:

            number = ord(value)

            if number > 255:

                raise ValueError(
                    "Character is outside ASCII range"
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

        # Allow temporary empty input
        if value == "":

            return

        try:

            number = self.parse_value(
                value,
                field_type
            )

            if number < 0 or number > 255:

                raise ValueError(
                    "Value must be between 0 and 255"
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
    # PARSE
    # ========================================================

    def parse_value(
        self,
        value,
        field_type
    ):

        # ----------------------------------------------------
        # DECIMAL
        # ----------------------------------------------------

        if field_type == "decimal":

            return int(
                value,
                10
            )

        # ----------------------------------------------------
        # HEX
        # ----------------------------------------------------

        if field_type == "hex":

            value = value.lower()

            if value.startswith("0x"):

                value = value[2:]

            if not value:

                raise ValueError(
                    "Invalid hexadecimal value"
                )

            return int(
                value,
                16
            )

        # ----------------------------------------------------
        # OCTAL
        # ----------------------------------------------------

        if field_type == "octal":

            value = value.lower()

            if value.startswith("0o"):

                value = value[2:]

            if not value:

                raise ValueError(
                    "Invalid octal value"
                )

            return int(
                value,
                8
            )

        # ----------------------------------------------------
        # BINARY
        # ----------------------------------------------------

        if field_type == "binary":

            value = value.lower()

            if value.startswith("0b"):

                value = value[2:]

            if not value:

                raise ValueError(
                    "Invalid binary value"
                )

            return int(
                value,
                2
            )

        # ----------------------------------------------------
        # ASCII
        # ----------------------------------------------------

        if field_type == "ascii":

            if len(value) != 1:

                raise ValueError(
                    "ASCII character must contain one character"
                )

            return ord(value)

        raise ValueError(
            "Invalid input"
        )

    # ========================================================
    # UPDATE ALL FIELDS
    # ========================================================

    def update_all(
        self,
        number,
        source=None
    ):

        values = {

            "decimal":
                str(number),

            "hex":
                format(
                    number,
                    "02X"
                ),

            "octal":
                format(
                    number,
                    "o"
                ),

            "binary":
                format(
                    number,
                    "08b"
                ),

            "ascii":
                chr(number)
        }

        self.updating = True

        try:

            # ------------------------------------------------
            # UPDATE CONVERSION FIELDS
            # ------------------------------------------------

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

            # ------------------------------------------------
            # UPDATE CHARACTER
            # ------------------------------------------------

            if source != "character":

                self.character_var.set(
                    chr(number)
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

        number = ord(character)

        values = {

            "decimal":
                str(number),

            "hex":
                format(
                    number,
                    "02X"
                ),

            "octal":
                format(
                    number,
                    "o"
                ),

            "binary":
                format(
                    number,
                    "08b"
                ),

            "ascii":
                character
        }

        self.updating = True

        try:

            self.character_var.set(
                character
            )

            for field_type, entry in self.entries.items():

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
    # STATUS / ERROR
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

            self.entries["decimal"],

            self.entries["hex"],

            self.entries["octal"],

            self.entries["binary"],

            self.entries["ascii"]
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

                previous = widgets[index - 1]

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

                next_widget = widgets[index + 1]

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

    app = ASCIIEncoder(
        root
    )

    root.mainloop()