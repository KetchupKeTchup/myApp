
# src/foodrate/FoodUi.py
from PyQt6.QtWidgets import QAbstractItemView, QHeaderView, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit, QProgressBar,QDialog,QFormLayout,QDialogButtonBox, QTableWidget, QDoubleSpinBox

from PyQt6.QtCore import Qt

class FoodUi(QWidget):
    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Викликаємо методи, які малюють окремі блоки
        self._setup_calories_section(layout)
        self._setup_input_section(layout)
        self._setup_macros_section(layout)
        self._setup_meals_section(layout)
        self._btn_filter(layout)
        

        layout.addStretch()  # Додаємо розтягування, щоб блоки були зверху


    def _setup_calories_section(self, parent_layout):
        # Створення віджетта тексту QLabel для відображення калорй
        # Використовується self для того щоб в подальшому можна було до нього звернутись і міняти значення
        self.lbl_calorise = QLabel("0")
        
        # Прив'язка ID до цього елемента для стилів
        self.lbl_calorise.setObjectName("calories_main")
        
        # Вирівнюємо текст рівно по центру
        self.lbl_calorise.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        # Просто текст для калорій
        # self не використовується, томущо це просто текст в цьому випадку і змінюватись він не буде
        lbl_subtitle = QLabel("Kcal")
        lbl_subtitle.setObjectName("calories_progress")
        lbl_subtitle.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        # Полоска прогресу(self для того щоб звиртатись і змінювати параметри)
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("calories_progress")
        self.progress_bar.setFixedHeight(4) # Просто фіксуємо висоту в 4 пікселі
        self.progress_bar.setTextVisible(False) # Приховуємо текст відсотків, типово QProgressBar пише "0%"
        self.progress_bar.setValue(0) # Стартове значення 0

        # Почергі складаємо всі віджети
        parent_layout.addWidget(self.lbl_calorise)
        parent_layout.addWidget(lbl_subtitle)
        parent_layout.addWidget(self.progress_bar)
        parent_layout.addSpacing(10) # 20 пікселів з низу аби відділити від наступного блоку
    
    
    def _setup_input_section(self,parent_layout):
        self.btn_layout = QHBoxLayout()

        self.btn_add = QPushButton("+ Додати прийом їжі")
        self.btn_add.setObjectName("btn_add")
        self.btn_add.setFixedHeight(45)
        # Зміна курсора миші на вказівний палець
        self.btn_add.setCursor(Qt.CursorShape.PointingHandCursor)   
        
        self.btn_add_menu = QPushButton("+ Додати страву")
        self.btn_add_menu.setObjectName("btn_add")
        self.btn_add_menu.setFixedHeight(45)
        # Зміна курсора миші на вказівний палець
        self.btn_add_menu.setCursor(Qt.CursorShape.PointingHandCursor)   

        self.btn_add_product = QPushButton("+ Додати продукт")
        self.btn_add_product.setObjectName("btn_add")
        self.btn_add_product.setFixedHeight(45)
        self.btn_add_product.setCursor(Qt.CursorShape.PointingHandCursor)   

        self.btn_layout.addWidget(self.btn_add)
        self.btn_layout.addWidget(self.btn_add_menu)
        self.btn_layout.addWidget(self.btn_add_product)
        self.btn_layout.addStretch()
        
        parent_layout.addLayout(self.btn_layout)
        parent_layout.addSpacing(5) 
    
    def _setup_meals_section(self, parent_layout):
        """таблиця продуктів, які були додані"""
        
        self.meals_table = QTableWidget()
        self.meals_table.setFixedSize(1200,250)
        self.meals_table.setColumnCount(6)
        self.meals_table.setHorizontalHeaderLabels(["Назва", "Вага (г)", "Ккал", "Білки", "Вуглеводи", "Жири"])  
        self.meals_table.setObjectName("meals_table") 

        # Поведіння таблиці
        for i in range(1, 6):
            self.meals_table.horizontalHeader().setSectionResizeMode(i, QHeaderView.ResizeMode.Fixed)  # Фіксуємо ширину колонок з 1 по 5
        self.meals_table.setColumnWidth(1, 90)  # Вага
        self.meals_table.setColumnWidth(2, 90)  # Ккал
        self.meals_table.setColumnWidth(3, 80)  # Білки
        self.meals_table.setColumnWidth(4, 100)  # Вуглеводи
        self.meals_table.setColumnWidth(5, 80)  # Жири
        self.meals_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)

        # Приховує ліву колонку з номерами рядків
        self.meals_table.verticalHeader().setVisible(False)

        # Виділення всього рядка при настисканні на будь яке місце
        self.meals_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        # прибирає аутлайн
        self.meals_table.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        parent_layout.addWidget(self.meals_table)
        parent_layout.addSpacing(10)
        
    def _setup_macros_section(self, parent_layout):
        # Блок 4: Відображення макронутрієнтів (білки, вуглеводи, жири)
        self.macros_style = QWidget()
        self.macros_style.setObjectName("macros_style")
        self.macros_style.setContentsMargins(0, 15, 0, 15) # Встановлює відстані між краями padding не працює в стилях QSS,тому використовується setContentsMargins
        
        self.macros_layout = QHBoxLayout(self.macros_style)
        
        self.lbl_protein = self._create_macro_widget("Білки", "0", self.macros_layout)
        self.lbl_carbs = self._create_macro_widget("Вуглеводи", "0", self.macros_layout)
        self.lbl_fat = self._create_macro_widget("Жири", "0", self.macros_layout)

        parent_layout.addWidget(self.macros_style)

    def _create_macro_widget(self, name, default_value, parent_layout):
        # Створює віджет для макронутрієнта (назва + значення) і додає його в батьківський макет
        m_layout = QHBoxLayout()
        m_layout.setContentsMargins(0,0,0,0)
        
        m_container = QWidget()
        m_container.setObjectName("macro_conteiner")
        m_container.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True) # Дозволяє стилізувати фон віджета через QSS
        

        m_container_layout = QVBoxLayout(m_container)

        m_name = QLabel(name)
        m_name.setProperty("cssClass", "macro_name") # Використовується для додавання 
                                                     # стилів групи однакових елементів setObjectName використовується як id і для кожного елемента потрібний унікальний

        m_val = QLabel(default_value)
        m_val.setProperty("cssClass", "macro_val")

        m_container_layout.addWidget(m_name, alignment=Qt.AlignmentFlag.AlignCenter)
        m_container_layout.addWidget(m_val, alignment=Qt.AlignmentFlag.AlignCenter)

        m_layout.addWidget(m_container)
        parent_layout.addLayout(m_layout)
        return m_val

    def _btn_filter(self,paren_layout):
        btn_QH_layout = QHBoxLayout()

        self.btn_today = QPushButton("За сьогодні")
        self.btn_today.setProperty("cssClass", "btn_filter")
        self.btn_today.setFixedSize(200,35)
        
        self.btn_week = QPushButton("За тиждень")
        self.btn_week.setProperty("cssClass", "btn_filter")
        self.btn_week.setFixedSize(200,35)

        btn_QH_layout.addStretch()
        btn_QH_layout.setContentsMargins(0,0,0,0)
        btn_QH_layout.addWidget(self.btn_today)
        btn_QH_layout.addWidget(self.btn_week)

        paren_layout.addLayout(btn_QH_layout)

class AddProductDialog(QDialog):
    # Діалогове вікно для додавання нового прийому їжі

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Додати новий продукт")
        self.setObjectName("dialog_title")

        layout = QVBoxLayout(self)
        form_layout = QFormLayout()

        # Поле для назви продукта-страви
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Молоко")

        # Поля для цифр
        self.mass_input = QDoubleSpinBox()
        self.mass_input.setSpecialValueText(" ")
        self.mass_input.setMaximum(10000)
        self.mass_input.setDecimals(0)
        
        self.kkal_input = QDoubleSpinBox()
        self.kkal_input.setSpecialValueText(" ")
        self.kkal_input.setMaximum(10000)
        self.kkal_input.setDecimals(0)
        
        self.prot_input = QDoubleSpinBox()
        self.prot_input.setSpecialValueText(" ")
        self.prot_input.setMaximum(10000)
        self.prot_input.setDecimals(0)

        self.carbs_input = QDoubleSpinBox()
        self.carbs_input.setSpecialValueText(" ")
        self.carbs_input.setMaximum(10000)
        self.carbs_input.setDecimals(0)

        self.fat_input = QDoubleSpinBox()
        self.fat_input.setSpecialValueText(" ")
        self.fat_input.setMaximum(10000)
        self.fat_input.setDecimals(0)
        

        # прописуємо стилі всім полям одночасно
        for inp in [self.mass_input, self.kkal_input, self.prot_input, self.carbs_input, self.fat_input]:
            inp.setObjectName("input_style")

        form_layout.addRow("Назва продукту:", self.name_input)
        form_layout.addRow("Вага (г):", self.mass_input)
        form_layout.addRow("Ккал на 100г:", self.kkal_input)
        form_layout.addRow("Білки на 100г:", self.prot_input)
        form_layout.addRow("Вуглеводи на 100г:", self.carbs_input)
        form_layout.addRow("Жири на 100г:", self.fat_input)

        layout.addLayout(form_layout)

        self.buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        self.buttons.accepted.connect(self.accept)
        self.buttons.rejected.connect(self.reject)
        layout.addWidget(self.buttons)

    def get_data(self):
        # Збирає всі дані з полів і повертає їх у вигляді кортежу, або None якщо дані некоректні
        try:
            name = self.name_input.text().strip()
            if not name:
                return None
            return(
                name,
                float(self.mass_input.text()),
                float(self.kkal_input.text()),
                float(self.prot_input.text()),
                float(self.carbs_input.text()),
                float(self.fat_input.text())
            )
        except ValueError:
            return None

class AddProductWindow(QDialog):
    pass

class EditProductDialog(QDialog):
    """Вікно для редагування записів"""

    def __init__(self, current_data, parent=None):
        super().__init__(parent)
        self.current_product_data = []
        self.new_product_data = []


        self.setWindowTitle("Редагувати продукт")
        self.setFixedSize(500,600)

        main_layout = QHBoxLayout(self)

        layout = QFormLayout()

        type_name_lable = QLabel("Назва продукта:")
        self.type_name = QLineEdit()
        self.type_name.setText(current_data[1] if current_data[1] else "Назва продукта")

        mass_lable = QLabel("Вага продукта:")
        self.mass_input = QDoubleSpinBox()
        self.mass_input.setSpecialValueText(" ")
        self.mass_input.setMaximum(10000)
        self.mass_input.setDecimals(1)
        self.mass_input.setValue(current_data[2] if current_data[2] else 0)

        kkal_lable = QLabel("Калорії на 100г: ")
        self.kkal_input = QDoubleSpinBox()
        self.kkal_input.setSpecialValueText(" ")
        self.kkal_input.setMaximum(10000)
        self.kkal_input.setDecimals(1)
        self.kkal_input.setValue(current_data[3] if current_data[3] else 0)

        prot_lable = QLabel("Протеїн на 100г: ")
        self.prot_input = QDoubleSpinBox()
        self.prot_input.setSpecialValueText(" ")
        self.prot_input.setMaximum(10000)
        self.prot_input.setDecimals(1)
        self.prot_input.setValue(current_data[4] if current_data[4] else 0)

        carbs_lable = QLabel("Вугливоди на 100г: ")
        self.carbs_input = QDoubleSpinBox()
        self.carbs_input.setSpecialValueText(" ")
        self.carbs_input.setMaximum(10000)
        self.carbs_input.setDecimals(1)
        self.carbs_input.setValue(current_data[5] if current_data[5] else 0)

        fat_lable = QLabel("Жири на 100г: ")
        self.fat_input = QDoubleSpinBox()
        self.fat_input.setSpecialValueText(" ")
        self.fat_input.setMaximum(10000)
        self.fat_input.setDecimals(1)
        self.fat_input.setValue(current_data[6] if current_data[6] else 0)


        if current_data[7]:
            date_lable = QLabel(f"Дата додавання: {current_data[7]}" )
        else:
            date_lable = QLabel(f"Дата додавання: невідома" )
        
        layout.addWidget(type_name_lable); layout.addRow(self.type_name)  
        layout.addWidget(mass_lable);      layout.addRow(self.mass_input)
        layout.addWidget(kkal_lable);      layout.addRow(self.kkal_input)
        layout.addWidget(prot_lable);      layout.addRow(self.prot_input)
        layout.addWidget(carbs_lable);     layout.addRow(self.carbs_input)
        layout.addWidget(fat_lable);       layout.addRow(self.fat_input)
        layout.addWidget(date_lable)

        main_layout.addLayout(layout)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Yes | QDialogButtonBox.StandardButton.No)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        
        main_layout.addWidget(buttons)



    








