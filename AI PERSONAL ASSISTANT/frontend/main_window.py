from PyQt6.QtWidgets import QListWidgetItem
from PyQt6.QtGui import QColor
from backend.charts import show_task_chart
from PyQt6.QtWidgets import QScrollArea
from datetime import datetime
from frontend.particles import ParticleWidget
from PyQt6.QtWidgets import QGraphicsDropShadowEffect
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QListWidget,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QMessageBox
)

from PyQt6.QtCore import (
    Qt,
    QPropertyAnimation
)

from PyQt6.QtGui import (
    QFont
)

from backend.task_manager import (
    add_task,
    get_tasks,
    delete_task,
    complete_task
)

from backend.ml_model import (
    predict_priority
)

from backend.scheduler import (
    generate_schedule
)

from backend.chatbot import (
    chatbot_response
)


class MainWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "AI Productivity Assistant"
        )

        self.resize(1400, 800)

        self.setStyleSheet("""
        
        MainWindow {
            background-color: rgb(12, 15, 29); 
            color: white;
            font-family: Segoe UI;
        }

        QFrame {
            background-color: rgba(20, 25, 45, 0.6); 
            border-radius: 25px;
            border: 1px solid rgba(0, 240, 255, 0.35);
        }

        QLabel {
            background: transparent;
            color: white;
        }

        QLineEdit {
            background-color: rgba(10, 12, 22, 0.8);
            border: 1px solid rgba(0, 240, 255, 0.4);
            border-radius: 12px;
            padding: 12px;
            color: white;
            font-size: 14px;
        }

        QListWidget {
            background-color: rgba(10, 12, 22, 0.8);
            border-radius: 15px;
            border: 1px solid rgba(0, 240, 255, 0.4);
            padding: 10px;
            color: white;
            font-size: 14px;
        }

        QTextEdit {
            background-color: rgba(10, 12, 22, 0.8);
            border-radius: 15px;
            border: 1px solid rgba(0, 240, 255, 0.4);
            padding: 10px;
            color: white;
            font-size: 14px;
        }

        QPushButton {
            background-color: #00f0ff;
            color: #0c0f1d;
            border-radius: 14px;
            padding: 12px;
            font-weight: bold;
            font-size: 14px;
        }

        QPushButton:hover {
            background-color: #ffffff;
            color: #0c0f1d;
        }

        """)
        
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, False)
        self.setObjectName("MainWindow")

        # ========================================================= #
        # MAIN LAYOUT
        # ========================================================= #

        main_layout = QHBoxLayout()

        # ========================================================= #
        # LEFT PANEL
        # ========================================================= #

        left_panel = QFrame()
        left_shadow = QGraphicsDropShadowEffect()

        left_shadow.setBlurRadius(40)
        left_shadow.setXOffset(0)
        left_shadow.setYOffset(0)
        left_shadow.setColor(Qt.GlobalColor.cyan)

        left_panel.setGraphicsEffect(left_shadow)
        left_layout = QVBoxLayout()

        # ---------------- TITLE ---------------- #

        title = QLabel(
            "AI Productivity Dashboard"
        )

        current_time = datetime.now().strftime(
            "%d-%m-%Y  |  %I:%M %p"
        )   

        time_label = QLabel(
            f"Current Time: {current_time}"
        )

        time_label.setStyleSheet("""
            color: #00f0ff;
            font-size: 14px;
            padding-left: 10px;
        """)

        left_layout.addWidget(time_label)

        title.setFont(
            QFont(
                "Segoe UI",
                22,
                QFont.Weight.Bold
            )
        )

        title.setStyleSheet("""
            color: #00f0ff;
            padding: 10px;
        """)

        left_layout.addWidget(title)

        # ---------------- INPUTS ---------------- #

        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText(
            "Enter Task"
        )
        left_layout.addWidget(self.task_input)

        self.deadline_input = QLineEdit()
        self.deadline_input.setPlaceholderText(
            "Deadline (days)"
        )
        left_layout.addWidget(self.deadline_input)

        self.importance_input = QLineEdit()
        self.importance_input.setPlaceholderText(
            "Importance (1-5)"
        )
        left_layout.addWidget(self.importance_input)

        # ---------------- BUTTON ---------------- #

        self.add_btn = QPushButton(
            "Add AI Task"
        )

        self.add_btn.clicked.connect(
            self.handle_add_task
        )

        left_layout.addWidget(self.add_btn)

        self.delete_btn = QPushButton(
            "Delete Selected Task"
        )

        self.delete_btn.clicked.connect(
            self.delete_selected_task
        )       

        left_layout.addWidget(self.delete_btn)

        self.complete_btn = QPushButton(
            "Mark As Completed"
        )

        self.complete_btn.clicked.connect(
            self.complete_selected_task
        )

        left_layout.addWidget(
            self.complete_btn
        )

        # ---------------- TASK LIST ---------------- #

        # ===================================================== #
                        # PENDING TASKS
        # ===================================================== #

        pending_label = QLabel("Pending Tasks")

        pending_label.setStyleSheet("""
            color: #00f0ff;
            font-size: 16px;
            font-weight: bold;
        """)

        left_layout.addWidget(pending_label)

        self.task_list = QListWidget()

        self.task_list.setStyleSheet("""
            background-color: rgba(20,20,35,0.85);
            color: white;
            border: 1px solid #00f0ff;
            border-radius: 12px;
            padding: 8px;
            font-size: 13px;
        """)

        left_layout.addWidget(
            self.task_list,
            3
        )

        # ===================================================== #
                    # COMPLETED TASKS
        # ===================================================== #

        completed_label = QLabel("Completed Tasks")

        completed_label.setStyleSheet("""
            color: #00ff99;
            font-size: 16px;
            font-weight: bold;
        """)

        left_layout.addWidget(completed_label)

        self.completed_list = QListWidget()

        self.completed_list.setStyleSheet("""
            background-color: rgba(20,20,35,0.85);
            color: #aaaaaa;
            border: 1px solid #00ff99;
            border-radius: 12px;
            padding: 8px;
            font-size: 13px;
        """)

        left_layout.addWidget(
            self.completed_list,
            2
        )

        # ---------------- SCHEDULE BUTTON ---------------- #

        self.schedule_btn = QPushButton(
            "Generate AI Schedule"
        )

        self.schedule_btn.clicked.connect(
            self.show_schedule
        )

        left_layout.addWidget(self.schedule_btn)

        left_panel.setLayout(left_layout)

#Charts button
        self.chart_btn = QPushButton(
            "Show Analytics"
        )   

        self.chart_btn.clicked.connect(
            show_task_chart
        )

        left_layout.addWidget(self.chart_btn)

        scroll = QScrollArea()

        scroll.setWidgetResizable(True)

        scroll.setWidget(left_panel)

        scroll.setStyleSheet("""
            border: none;
        """)
        # ========================================================= #
        # RIGHT PANEL
        # ========================================================= #

        right_panel = QFrame()
        right_shadow = QGraphicsDropShadowEffect()

        right_shadow.setBlurRadius(40)
        right_shadow.setXOffset(0)
        right_shadow.setYOffset(0)
        right_shadow.setColor(Qt.GlobalColor.magenta)

        right_panel.setGraphicsEffect(right_shadow)
        right_layout = QVBoxLayout()

        chatbot_title = QLabel(
            "AI Assistant"
        )

        chatbot_title.setFont(
            QFont(
                "Segoe UI",
                18,
                QFont.Weight.Bold
            )
        )

        chatbot_title.setStyleSheet("""
            color: #ff007f;
            padding: 10px;
        """)

        right_layout.addWidget(chatbot_title)

        # ---------------- CHAT AREA ---------------- #

        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)
        right_layout.addWidget(self.chat_area)

        # ---------------- USER INPUT ---------------- #

        self.chat_input = QLineEdit()
        self.chat_input.setPlaceholderText(
            "Ask your AI assistant..."
        )
        right_layout.addWidget(self.chat_input)

        # ---------------- SEND BUTTON ---------------- #

        self.send_btn = QPushButton(
            "Send"
        )

        self.send_btn.clicked.connect(
            self.send_message
        )

        right_layout.addWidget(self.send_btn)

        right_panel.setLayout(right_layout)

        # ===================================================== #
                    # URGENT TASKS PANEL
        # ===================================================== #

        urgent_label = QLabel("Urgent Tasks")

        urgent_label.setStyleSheet("""
            color: #ff4d6d;
            font-size: 16px;
            font-weight: bold;
        """)

        right_layout.addWidget(urgent_label)

        self.urgent_box = QTextEdit()

        self.urgent_box.setReadOnly(True)

        self.urgent_box.setFixedHeight(120)

        self.urgent_box.setStyleSheet("""
            background-color: rgba(20,20,35,0.85);
            color: #ff4d6d;
            border: 1px solid #ff4d6d;
            border-radius: 12px;
            padding: 10px;
        """)

        right_layout.addWidget(self.urgent_box)

        # ===================================================== #   
                    # AI INSIGHTS PANEL
        # ===================================================== #

        insights_label = QLabel("AI Insights")

        insights_label.setStyleSheet("""
            color: #00f0ff;
            font-size: 16px;
            font-weight: bold;
        """)

        right_layout.addWidget(insights_label)

        self.insights_box = QTextEdit()

        self.insights_box.setReadOnly(True)

        self.insights_box.setFixedHeight(220)

        self.insights_box.setStyleSheet("""
            background-color: rgba(20,20,35,0.85);
            color: white;
            border: 1px solid #00f0ff;
            border-radius: 12px;
            padding: 10px;
        """)

        right_layout.addWidget(self.insights_box)


        # ========================================================= #
        # ADD PANELS TO MAIN LAYOUT
        # ========================================================= #

        main_layout.addWidget(
            scroll,
            2
        )

        main_layout.addWidget(
            right_panel,
            1
        )

        self.setLayout(main_layout)

        # ========================================================= #
        # FOREGROUND PARTICLE OVERLAY (Brought to front layer)
        # ========================================================= #
        self.particles = ParticleWidget(self)
        self.particles.setGeometry(0, 0, 1400, 800)
        
        # Pulls the particle canvas above all inputs and text layers
        self.particles.raise_()
        
        # Allows you to click "through" the particles onto your widgets seamlessly
        self.particles.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

        # ========================================================= #
        # FADE ANIMATION
        # ========================================================= #

        self.fade_animation()

        # ========================================================= #
        # LOAD SAVED TASKS
        # ========================================================= #

        self.load_tasks()
        # ============================================================= #

    def fade_animation(self):

        self.anim = QPropertyAnimation(
            self,
            b"windowOpacity"
        )

        self.anim.setDuration(1000)
        self.anim.setStartValue(0)
        self.anim.setEndValue(1)
        self.anim.start()

    # ============================================================= #

    def handle_add_task(self):

        task = self.task_input.text().strip()
        deadline = self.deadline_input.text().strip()
        importance = self.importance_input.text().strip()

        if (
        task == ""
        or deadline == ""
        or importance == ""
        ):

            QMessageBox.warning(
                self,
                "Input Error",
                "Please fill all fields"
            )

            return

        if not deadline.isdigit():

            QMessageBox.warning(
                self,
                "Input Error",
                "Deadline must be a number"
            )

            return

        if not importance.isdigit():

            QMessageBox.warning(
                self,
                "Input Error",
                "Importance must be a number"
            )

            return

        importance = int(importance)

        if importance < 1 or importance > 5:

            QMessageBox.warning(
                self,
                "Input Error",
                "Importance must be between 1 and 5"
            )

            return

        priority = predict_priority(
            int(deadline),
            importance
        )

        add_task(
            task,
            deadline,
            importance,
            priority
        )

        task_text = (
            f"{task} | "
            f"{priority} | "
            f"Pending"
        )

        self.add_colored_task_item(
            self.task_list,
            task_text,
            priority
        )

        self.button_animation()

        self.task_input.clear()

        self.deadline_input.clear()

        self.importance_input.clear()

    # ============================================================= #

    def delete_selected_task(self):

        selected = self.task_list.currentItem()

        if selected is None:

            QMessageBox.warning(
                self,
                "Error",
                "Please select a task"
            )

            return

        item_text = selected.text()

        task_name = item_text.split("|")[0].strip()

        delete_task(task_name)

        self.task_list.takeItem(
            self.task_list.row(selected)
        )

    def button_animation(self):

        self.btn_anim = QPropertyAnimation(
            self.add_btn,
            b"geometry"
        )

        self.btn_anim.setDuration(200)
        rect = self.add_btn.geometry()
        self.btn_anim.setStartValue(rect)
        self.btn_anim.setEndValue(
            rect.adjusted(
                -5,
                -5,
                5,
                5
            )
        )

        self.btn_anim.start()


    def add_colored_task_item(self,list_widget,text,priority,completed=False):

        item = QListWidgetItem(text)

    # ========================================= #
    # COMPLETED TASKS
    # ========================================= #

        if completed:

            item.setForeground(
                QColor("#00ff99")
            )

    # ========================================= #
    # PRIORITY COLORS
    # ========================================= #

        else:

            if priority == "High":

                item.setForeground(
                    QColor("#ff4d6d")
                )

            elif priority == "Medium":

                item.setForeground(
                    QColor("#ffd60a")
                )

            else:

                item.setForeground(
                    QColor("#00ff99")
                )

        list_widget.addItem(item)

    # ============================================================= #

    def show_schedule(self):

        tasks = get_tasks()

        recommendations = generate_schedule(
            tasks
        )

    # ============================================ #
    # AI INSIGHTS
    # ============================================ #

        self.insights_box.clear()

        for rec in recommendations:

            self.insights_box.append(
                f"• {rec}"
            )

    # ============================================ #
    # URGENT TASKS
    # ============================================ #

        self.urgent_box.clear()

        for _, task in tasks.iterrows():

            if (
                int(task["deadline"]) <= 1
                and task["status"] != "Completed"
            ):

                self.urgent_box.append(
                    f"⚠ {task['task']}"
                )
    # ============================================================= #
    def send_message(self):

        text = self.chat_input.text()

        if text == "":
            return

        response = chatbot_response(
            text,
            get_tasks()
        )

        self.chat_area.append(
            f"<span style='color:#00f0ff;'>You:</span> {text}"
        )

        self.chat_area.append(
            f"<span style='color:#ff007f;'>AI:</span> {response}<br>"
        )

        self.chat_input.clear()

    def complete_selected_task(self):

        selected = self.task_list.currentItem()

        if selected is None:

            QMessageBox.warning(
                self,
                "Error",
                "Please select a task"
            )

            return

        item_text = selected.text()

        task_name = item_text.split("|")[0].strip()

        complete_task(task_name)

        completed_text = item_text.replace(
            "Pending",
            "Completed"
        )

        priority = item_text.split("|")[1].strip()

        self.add_colored_task_item(
            self.completed_list,
            completed_text,
            priority,
            True
        )

        self.task_list.takeItem(
            self.task_list.row(selected)
        )

    def load_tasks(self):

        tasks = get_tasks()

        self.task_list.clear()

        self.completed_list.clear()

        for _, task in tasks.iterrows():

            task_text = (
                f"{task['task']} | "
                f"{task['priority']} | "
                f"{task['status']}"
            )

            if task["status"] == "Completed":

                self.add_colored_task_item(
                    self.completed_list,
                    task_text,
                    task["priority"],
                    True
            )

            else:

                self.add_colored_task_item(
                    self.task_list,
                    task_text,
                    task["priority"]
        )
    # ============================================================= #

    def resizeEvent(self, event):

        self.particles.setGeometry(
            0,
            0,
            self.width(),
            self.height()
        )
        
        # Maintains the top-layer hierarchy on window window adjustment triggers
        self.particles.raise_()

        super().resizeEvent(event)