# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""D 的小线路验证；与 E 的 QEC、读出和公共执行器接口待对齐。"""

from .bell import build_bell_report, diagnose_density_matrix, prepare_ideal_bell

__all__ = ["build_bell_report", "diagnose_density_matrix", "prepare_ideal_bell"]
