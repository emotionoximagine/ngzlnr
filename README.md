> 📊 **free trading signals — daily picks** · [daily picks](https://194-242-56-10.sslip.io/m/gh)

# QuantumComputer · ⁸⁷Rb Neutral-Atom Quantum Computer Simulation

A five-person collaborative project for an optics seminar. We use Python to track ⁸⁷Rb atoms through the full process—from loading and optical-tweezer transport to the Rydberg CZ gate and camera readout—and use Blender to show the optical paths and gate-region timing. Bell states and two-qubit Grover circuits are used to check losses at each stage, and a distance-3 surface code is used to study how gate errors affect error correction.

[AtomLab graphical workbench](ui/README.md) · [Full-assembly setup and replay](docs/整机装配说明.md) · [Blender project](results/ce-assembly/vacuum_bench.blend) · [Two-atom experiment bench](docs/experiment.md) · [Array rearrangement and circuit results](docs/D-week2-handoff.md)

[Course simulation stage audit, metrics summary table, and reproduction entry point](docs/final-draft-audit.md)

![Two-atom virtual experiment bench assembly, showing the rubidium source, vacuum transport, science chamber, and control optics](results/ce-assembly/vacuum_bench.png)

## How to interpret the Bell simulation results

In [a joint 70S simulation](results/week2/d_handoff/ce/report.json), the initial loading layout is fixed at `p04_t0000`, and the simulation is repeated 20,000 times. The state fidelity before readout and the final readout success rate measure different parts of the process.

| Metric | Result | Calculation scope |
| -------------- | -----: | ------------------------------------------ |
| Bell-state fidelity before readout | 97.86% | Considers only atom pairs that survived before the gate and did not leak; calculates the overlap between the quantum state and the target state |
| Even-parity fraction among readable samples | 89.25% | Of 11,566 readable results, 10,323 read `00` or `11` |
| Bell success rate for a given layout | 51.62% | The same 10,323 successes divided by all 20,000 attempts, including transport, gate, and readout losses |

Of the 20,000 attempts, 7,252 lost atoms during readout. If you also want to include loading failures, see [multi-layout batch comparison](docs/D-week2-handoff.md#四组批量结果). All of the above are model results; physical parameters still need experimental calibration.

## Quick start

The [project](pyproject.toml) requires Python 3.11 or later. The commands below use Python 3.12, matching the environment used to generate the [dependency lock file](requirements-lock.txt).

```bash
git clone https://github.com/RealRoller233/QuantumComputer.git
cd QuantumComputer
```

Create and activate a virtual environment in the repository root.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

After activating the environment, install the project and test dependencies.

```bash
python -m pip install -c requirements-lock.txt -e ".[test]"
```

### Interactive simulation with AtomLab

Run the following command from the repository root, and the browser will open the [local workbench](http://127.0.0.1:8766/). Keep the terminal open while using it.

```bash
python ui/lab.py --open
```

On first use, you can compare the two 70S reference reports without recomputing. Set the 201.98 μK camera report as the baseline, select the 5 μK camera report from Experiment Records, and open Experiment Comparison. Under the same initial layout, the Bell success rate for the given layout increases from 51.62% to 74.54%. 5 μK is an additional cooling assumption.

The workbench supports selecting devices in the model tree or 3D apparatus, modifying parameters, replaying operations according to the control schedule, and sweeping a single parameter and exporting CSV. For 53S, you can adjust the number of attempts; the 70S Bell and Grover circuits are each fixed at 20,000 attempts. Local runs are saved in `runs/ui/`. See [AtomLab usage instructions](ui/README.md).

### Running the 53S two-atom experiment bench from the command line

The following commands
python -m neutral_atom validate --config configs/week2/d_70s_ce.json --out runs/array-01
```

| 想验证什么                 | `validate --config` 的输入                                                             | 说明                                                             |
| --------------------- | ----------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| 双原子光路和像素读出            | [configs/experiment.json](configs/experiment.json)                                  | 上面的入门示例，使用 53S 门模型，可调拉曼寻址和相机参数                                 |
| 阵列重排后运行 Bell 和 Grover | [configs/week2/d_70s_ce.json](configs/week2/d_70s_ce.json)                          | 使用给定占据、逐样本 70S CZ、拉曼 H 门和像素读出                                  |
| 比较输运初温的影响             | [制备温度](configs/week2/d_70s_thermal.json) · [5 μK 对照](configs/week2/d_70s_cold.json) | 两组均用独立读出模型，5 μK 是额外冷却假设                                        |
| 单独检查纠错工具链             | [configs/validation.json](configs/validation.json)                                  | 用演示噪声运行 Stim 抽样和 PyMatching 译码，检查 `validation/zero_noise.json` |

物理 CZ 接入表面码时，只在无泄漏条件下对门通道做 Pauli 扭转近似（Pauli twirling）。当前纠错对照未覆盖全过程原子损失、相机误判和全部耗散，尚不能据此判断整机纠错收益。详见[噪声映射记录](results/week2/d_handoff/ce/L4/mapping.json)。

## 模块与协作

| 分工               | 文档与结果                                                                                                                         |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| A · 原子制备、装载与相互作用 | [制备与装载统计](docs/l2-preparation-week2.md) · [温度、占据和 70S 能谱](docs/a-week2-thermal-handoff.md)                                    |
| B · 里德伯门与误差分析    | [门参数复核](docs/gate-parameter-review.md) · [53S 基线](results/week2/l4_53s_reference/) · [70S 热样本](results/week2/l4_70s_thermal/) |
| C · 光路、寻址与时序     | [拉曼寻址](docs/c-optics.md) · [光学台与回放](docs/c-bench.md) · [参数传递](docs/parameter-flow.md)                                         |
| D · 重排、搬运与算法     | [重排接口](docs/D-json-interface.md) · [Bell 与 Grover 联调](docs/D-week2-handoff.md)                                                |
| E · 系统集成、读出与纠错   | [仿真框架与纠错验收](docs/foundation.md) · [像素读出](docs/experiment.md) · [Bell 损失记录](results/week2/bell_loss_aware/)                    |

- [核心代码](code/neutral_atom/)和[输入契约](code/neutral_atom/foundation.json)定义计算流程与数据格式。[场景配置](configs/)引用[示例输入](examples/)和机器参数。
- [辅助脚本](scripts/)用于参数扫描与数据检查，[Blender 脚本](design/)用于装配和回放。[项目计划](PLAN_v2.md)和[文献台账](docs/references.md)记录设计目标与参数来源。
- 在个人分支 `feature/名字-主题` 上开发，开工前同步 `main`。代码改动用 `python -m pytest -q` 运行[测试](tests/)，在 PR 中注明复跑命令和结果。至少一位同学批准后由审核人合并，请勿直接推送到 `main`。
- 完整运行保留在本地 `runs/`，精选报告和图表放入 [results/](results/)。超过 10 MB 的原始数据、视频或未压缩演示文稿请使用共享存储。

[GNU GPL v3](LICENSE)


---

### 📡 Signals & updates

- **free trading signals — daily picks** → https://194-242-56-10.sslip.io/m/gh
- Daily picks, fresh setups. [Open →](https://194-242-56-10.sslip.io/m/gh)
