# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
import os
import tempfile
from utils.utils import get_port
from utils.lo_env import find_soffice_executable
STYLESHEET = """

QWidget { font-family: "Segoe UI", "Microsoft YaHei", sans-serif; font-size: 13px; color: #1e293b; }
QWidget#mainWindow { background-color: #f5f5f5; border-bottom-left-radius: 10px; border-bottom-right-radius: 10px; }
QWidget#listContainer { background-color: #ffffff; border-radius: 10px; border: none;}
QWidget#bottomContainer { background-color: transparent; }
QWidget#aboutFooter, QWidget#aboutHeader { background-color: #f8fafc; }
QWidget#statusContainer { background-color: transparent; }

/* ---------- 文本 ---------- */
QLabel#listStatusLabel { max-height: 20px; color: #64748b; font-size: 12px; padding-left: 2px; }
QLabel#statusLabel { color: #64748b; font-size: 11px; }
QLabel#preview_header { font-size: 15px; font-weight: 600; color: #0f172a; }
QLabel#copyrightLabel, QLabel#versionLabel { color: #94a3b8; font-size: 12px; }

/* ---------- 面板 ---------- */
QGroupBox { border: 1px solid #e2e8f0; border-radius: 10px; margin-top: 12px; padding-top: 10px; background-color: #ffffff; }
QGroupBox::title { subcontrol-origin: margin; left: 15px; padding: 0 8px; color: #475569; font-weight: 600; }

/* ---------- 按钮 ---------- */
QPushButton {
    background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px;
    padding: 6px 16px; color: #334155;
}
QPushButton:hover { background-color: #f1f5f9; border-color: #cbd5e1; }
QPushButton:pressed { background-color: #e2e8f0; border-color: #94a3b8; }
QPushButton:disabled { background-color: #f8fafc; color: #cbd5e1; border-color: #eef2f7; }
QPushButton:focus { outline: none; }

QPushButton#btnAddFile, QPushButton#btnAddFolder, QPushButton#btnDelFile { padding: 6px 14px; }
QPushButton#btnAddFile:hover, QPushButton#btnAddFolder:hover, QPushButton#btnDelFile:hover { background-color: #f1f5f9; }
QPushButton#btnDel { padding: 5px 12px; border-radius: 8px; border: none; }
QPushButton#btnDel:hover { background-color: #fee2e2; color: #b91c1c; }
QPushButton#btnDel:pressed { background-color: #fecaca; }
QPushButton#btnAbout { padding: 6px; font-size: 12px; color: #64748b; border: none; }
QPushButton#btnAbout:hover { background-color: #f1f5f9; }
QPushButton#btnSet { padding: 6px 12px; border-radius: 8px; border: none; }
QPushButton#btnSet:hover { background-color: #f1f5f9; }
QPushButton#btnSet:pressed { background-color: #e2e8f0; }

QPushButton#btnPrint {
    background-color: #4f46e5; color: #ffffff; padding: 8px 22px;
    border: none; border-radius: 8px; font-weight: 600;
}
QPushButton#btnPrint:hover { background-color: #4338ca; }
QPushButton#btnPrint:pressed { background-color: #3730a3; }
QPushButton#btnPrint:disabled { background-color: #c7d2fe; color: #ffffff; }

QPushButton#btnClose { background-color: #ffffff; color: #475569; border: 1px solid #e2e8f0; padding: 8px 22px; border-radius: 8px; }
QPushButton#btnClose:hover { background-color: #f8fafc; border-color: #cbd5e1; }

QPushButton#btnApplySingle { border: 1px solid #e2e8f0; border-radius: 8px; padding: 8px 18px; color: #334155; }
QPushButton#btnApplySingle:hover { background-color: #f8fafc; border-color: #cbd5e1; }
QPushButton#btnApplySingle:disabled { background-color: #f8fafc; color: #cbd5e1; border-color: #eef2f7; }
QPushButton#btnApplyAll { background-color: #059669; color: #ffffff; border: none; border-radius: 8px; padding: 8px 18px; font-weight: 600; }
QPushButton#btnApplyAll:hover { background-color: #047857; }
QPushButton#btnApplyAll:pressed { background-color: #065f46; }

/* ---------- 预览面板：胶囊导航 ---------- */
QPushButton#btnFirst, QPushButton#btnPrev, QPushButton#btnNext, QPushButton#btnLast {
    padding: 6px 14px; font-size: 12px; border-radius: 16px;
    background-color: #ffffff; border: 1px solid #e2e8f0; color: #475569;
}
QPushButton#btnFirst:hover, QPushButton#btnPrev:hover,
QPushButton#btnNext:hover, QPushButton#btnLast:hover {
    background-color: #eef2ff; border-color: #c7d2fe; color: #4338ca;
}
QPushButton#btnFirst:pressed, QPushButton#btnPrev:pressed,
QPushButton#btnNext:pressed, QPushButton#btnLast:pressed {
    background-color: #e0e7ff; border-color: #a5b4fc;
}
QPushButton#btnFirst:disabled, QPushButton#btnPrev:disabled,
QPushButton#btnNext:disabled, QPushButton#btnLast:disabled {
    background-color: #f8fafc; color: #cbd5e1; border-color: #eef2f7;
}

QLabel#pageIndicator {
    background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 14px;
    padding: 5px 12px; color: #334155; font-size: 12px; font-weight: 600;
}
QLabel#previewTitle { font-size: 13px; font-weight: 600; color: #334155; }
QLabel#previewStatus {
    background-color: #f1f5f9; border-radius: 10px; padding: 3px 10px;
    color: #64748b; font-size: 11px;
}
QLabel#previewStatus[busy="true"] { background-color: #eef2ff; color: #4338ca; }
QLabel#categoryBadge {
    background-color: #f1f5f9; border-radius: 8px; padding: 9px 12px;
    color: #475569; font-size: 12px; font-weight: 600;
}

/* ---------- 预览舞台 ---------- */
QFrame#preview_frame { border-radius: 12px; border: 1px solid #e2e8f0; }
QWidget#preview_header_bar { background-color: red; }
QWidget#previewStage { background-color: #f1f5f9; border-radius: 10px; }

QProgressBar#previewProgress { background-color: #e2e8f0; border: none; height: 4px; border-radius: 2px; }
QProgressBar#previewProgress::chunk { background-color: #4f46e5; border-radius: 2px; }
QProgressBar[objectName^="progress_row_"] { border: none; border-radius: 5px; background-color: #eef2f7; text-align: center; }
QProgressBar[objectName^="progress_row_"]::chunk { background-color: #4f46e5; border-radius: 5px; }

/* ---------- 输入控件 ---------- */
QComboBox::down-arrow { image: url(':/images/resources/arrow_down.png'); width: 12px; height: 12px; margin-right: 4px; }
QComboBox::drop-down { border: none; width: 22px; }
QComboBox QAbstractItemView { background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; selection-background-color: #eef2ff; outline: none; padding: 4px; }
QComboBox QAbstractItemView::item { min-height: 30px; padding: 5px 10px; border: none; margin: 1px 2px; border-radius: 6px; }
QComboBox QAbstractItemView::item:selected { background-color: #eef2ff; color: #3730a3; border: none; }
QComboBox { border: 1px solid #e2e8f0; border-radius: 8px; padding: 6px 10px; background-color: #ffffff; selection-background-color: #4f46e5; }
QComboBox:hover { border-color: #cbd5e1; }
QComboBox:focus { border-color: #6366f1; }
QComboBox:disabled { background-color: #f8fafc; color: #cbd5e1; border: 1px solid #eef2f7; }

QLineEdit { border: 1px solid #e2e8f0; border-radius: 8px; background-color: #ffffff; selection-background-color: #4f46e5; height: 32px; padding: 0 10px; }
QLineEdit:focus { border-color: #6366f1; }
QLineEdit:disabled { background-color: #f8fafc; color: #cbd5e1; }

QSpinBox { border: 1px solid #e2e8f0; border-radius: 8px; padding: 0px; background-color: #ffffff; height: 32px; max-height: 32px; }
QSpinBox:focus { border-color: #6366f1; }
QSpinBox:disabled { background-color: #f8fafc; color: #cbd5e1; }
QSpinBox::up-button, QSpinBox::down-button { border: none; background: transparent; width: 0; }

/* ---------- 表格 ---------- */
QTableWidget { background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 10px; gridline-color: #f1f5f9; selection-background-color: #eef2ff; selection-color: #1e293b; }
QTableWidget::item { padding: 0px; border-bottom: 1px solid #f8fafc; }
QHeaderView { background-color: transparent; }
QHeaderView::section { background-color: #f8fafc; padding: 12px; border: none; text-align: center; color: #475569; font-weight: 600; }
QHeaderView::section:first { border-top-left-radius: 10px; }
QHeaderView::section:last { border-top-right-radius: 10px; }

/* ---------- 表格内嵌控件（页码范围 / 工作表 / 份数）---------- */
QLineEdit#cellRangeEdit, QComboBox#cellSheetCombo, QSpinBox#cellCopiesSpin {
    border: 1px solid #e2e8f0; border-radius: 8px; background-color: #f8fafc;
    color: #334155; font-size: 12px; height: 28px; padding: 0 8px;
}
QLineEdit#cellRangeEdit:hover, QComboBox#cellSheetCombo:hover,
QSpinBox#cellCopiesSpin:hover { background-color: #ffffff; border-color: #cbd5e1; }
QLineEdit#cellRangeEdit:focus, QComboBox#cellSheetCombo:focus,
QSpinBox#cellCopiesSpin:focus { background-color: #ffffff; border-color: #6366f1; }
QComboBox#cellSheetCombo { padding: 0 6px; }
QComboBox#cellSheetCombo::drop-down { width: 18px; }
QComboBox#cellSheetCombo QAbstractItemView {
    background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px;
    selection-background-color: #eef2ff; outline: none; padding: 4px;
}
QComboBox#cellSheetCombo QAbstractItemView::item {
    min-height: 28px; padding: 4px 10px; border: none; margin: 1px 2px; border-radius: 6px;
}
QComboBox#cellSheetCombo QAbstractItemView::item:selected {
    background-color: #eef2ff; color: #3730a3;
}

/* ---------- 选项卡 ---------- */
QDialog { background-color: #f3f5f5; }
QDialog#aboutDialog { background-color: #ffffff; }
QTabWidget#tab_file_type::pane { border: 1px solid #e2e8f0; border-bottom-left-radius: 10px; border-bottom-right-radius: 10px; margin-left: 1px; border-top-right-radius: 10px; background: #ffffff; top: -1px; }
QTabWidget#tab_file_type > QTabBar::tab { background: transparent; color: #64748b; border: none; padding: 9px 22px; margin-right: 4px; font-weight: 600; }
QTabWidget#tab_file_type > QTabBar::tab:hover:!selected { color: #334155; }
QTabWidget#tab_file_type > QTabBar::tab:selected { color: #4f46e5; border-bottom: 2px solid #4f46e5; }
QTabWidget#tab_file_type > QTabBar::tab:disabled { color: #cbd5e1; }
QTabWidget[objectName^="tab_layout"] > QTabBar { border: 1px solid #e2e8f0; border-radius: 8px; max-height: 40px; }
QTabWidget[objectName^="tab_layout"] > QTabBar::tab { padding: 4px 10px; margin: 3px 5px; background-color: transparent; border-radius: 6px; font-weight: normal; color: #64748b; }
QTabWidget[objectName^="tab_layout"] > QTabBar::tab:selected { background-color: #eef2ff; color: #4338ca; }
QTabWidget[objectName^="tab_layout"] > QTabBar::tab:hover { background-color: #f1f5f9; }
QTabWidget[objectName^="tab_layout"]:pane { margin-top: 6px; border: none; }

/* ---------- 其它 ---------- */
QFrame#footerFrame { background-color: transparent; border-top: 1px solid #e2e8f0; padding: 12px; }
QFrame[frameShape="4"] { color: #e2e8f0; }
QFrame#dividerLine { background-color: #e2e8f0; border: none; }
QScrollBar:vertical { border: none; background: transparent; width: 10px; margin: 2px; border-radius: 5px; }
QScrollBar::handle:vertical { background: #cbd5e1; min-height: 24px; border-radius: 5px; }
QScrollBar::handle:vertical:hover { background: #94a3b8; }
QScrollBar::add-line:vertical { height: 0px; subcontrol-position: bottom; subcontrol-origin: margin; }
QScrollBar::sub-line:vertical { height: 0px; subcontrol-position: top; subcontrol-origin: margin; }
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { background: none; }
QRadioButton:disabled { color: #cbd5e1; }
QCheckBox:disabled { color: #cbd5e1; }
"""

SUPPORTED_EXTENSIONS = {
    'PDF': ['.pdf','.ofd','.png','.jpg','.odg'],
    'Word': ['.doc', '.docx', '.odt'],
    'PPT': ['.ppt', '.pptx','.odp','.dps'],
    'Excel': ['.xls', '.xlsx', '.ods']
}

# 分别对应pdf|jpg|png|doc|docx|odt|ofd|odg
ALLOWED_MIMES = [
    'application/pdf',   # .pdf
    'application/ofd',  # .ofd
    'image/png',    # .png
    'image/jpeg',   # .jpg
    'application/vnd.oasis.opendocument.graphics',  # .odg
    'application/msword',   # .doc
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document',  # .docx
    'application/vnd.oasis.opendocument.text',  # .odt
    'application/vnd.ms-powerpoint',  # .ppt
    'application/vnd.openxmlformats-officedocument.presentationml.presentation',  # .pptx
    'application/vnd.oasis.opendocument.presentation', # .odp  
    'application/x-wps-office-dps',   # .dps
    'application/vnd.kingsoft.presentation', # .dps  
    'application/vnd.ms-excel', # .xls
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', # .xlsx
    'application/vnd.oasis.opendocument.spreadsheet'    # .ods
]

EXTENSION_TO_MIME_MAP = {
    '.pdf': ['application/pdf'],
    '.ofd': ['application/ofd', 'application/zip'],  # OFD 本质是 ZIP 格式
    '.jpg': ['image/jpeg'],
    '.png': ['image/png'],
    '.odg': ['application/vnd.oasis.opendocument.graphics'],
    '.doc': ['application/msword'],
    '.docx': ['application/vnd.openxmlformats-officedocument.wordprocessingml.document','application/msword'],
    '.odt': ['application/vnd.oasis.opendocument.text'],
    '.ppt': ['application/vnd.ms-powerpoint'],
    '.pptx': ['application/vnd.openxmlformats-officedocument.presentationml.presentation'],
    '.odp': ['application/vnd.oasis.opendocument.presentation'],
    '.dps': ['application/x-wps-office-dps','application/vnd.kingsoft.presentation','application/wps-office.dps',
            "application/vnd.openxmlformats-officedocument.presentationml.presentation",'application/vnd.ms-powerpoint', ],
    '.xls': ['application/vnd.ms-excel'],
    '.xlsx': ['application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'],
    '.ods': ['application/vnd.oasis.opendocument.spreadsheet']
}

# PDF、Word、PPT
FLAT_FILE_TYPES = ['PDF', 'Word','PPT','Excel']   

DEFAULT_PRINTER_ID = "__default_printer__"

PAPER_SIZES = [
    {"name": "A3", "width": 297, "height": 420},
    {"name": "A4", "width": 210, "height": 297},
    {"name": "A5", "width": 148, "height": 210},
    # B4 (JIS)
    {"name": "B4", "width": 257, "height": 364},
    # B5 (JIS)
    {"name": "B5", "width": 182, "height": 257},
    # 美国信函 (Letter)
    {"name": "Letter", "width": 216, "height": 279},
    # 美国法律 (Legal)
    {"name": "Legal", "width": 216, "height": 356},
    # 美国半报纸 (Tabloid)
    {"name": "Tabloid", "width": 279, "height": 432},   
    # 美国 (Statement)
    # {"name": "Statement", "width": 140, "height": 216},
    # 行政 (Executive)
    # {"name": "Executive", "width": 184, "height": 267},
]

CACHE_ROOT = os.path.join(tempfile.gettempdir(), "bp_cache")

UNO_CONST = {
    "UNO_PORT":get_port("LBP_UNO_PORT", 8100),
    "IPC_PORT":get_port("LBP_IPC_PORT", 58963),
    "MM_TO_PT":2.83465,
    "HOST":"127.0.0.1",
    "LO_EXECUTABLE":find_soffice_executable(),
    "PAPER_FORMAT":'com.sun.star.view.PaperFormat',
    "PAPER_ORIENTATION":'com.sun.star.view.PaperOrientation',
    "PDF_CACHE_DIR":os.path.join(CACHE_ROOT, "pdf"),
    "META_CACHE_DIR":os.path.join(CACHE_ROOT, "meta"),
    "SUBSET_FONTS_CACHE_DIR":os.path.join(CACHE_ROOT,"subset-fonts")
}

# 统一预创建缓存子目录，供各缓存模块直接使用
for _cache_dir in (
    UNO_CONST["PDF_CACHE_DIR"],
    UNO_CONST["META_CACHE_DIR"],
    UNO_CONST["SUBSET_FONTS_CACHE_DIR"],
):
    os.makedirs(_cache_dir, exist_ok=True)
del _cache_dir




