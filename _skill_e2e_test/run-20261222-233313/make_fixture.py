"""Create a synthetic academic paper fixture for the DeAIer end-to-end workflow test.

The document is deliberately synthetic. It contains formulaic, repetitive and
under-supported passages so that the review workflow has something to flag, and
a fixed set of invented numerical values so that number preservation can be
checked later. No statement about real authorship or real research is implied.
"""

from pathlib import Path

from docx import Document
from docx.shared import Pt

OUT = Path(__file__).with_name("fixture_paper.docx")

doc = Document()
doc.styles["Normal"].font.name = "Times New Roman"
doc.styles["Normal"].font.size = Pt(11)

doc.add_heading("Adaptive Scheduling for Low-Power Edge Inference in Campus Sensor Networks", level=0)

doc.add_paragraph("Test Fixture Author")
doc.add_paragraph("Department of Computer Science, Example University")
doc.add_paragraph("Keywords: edge computing; scheduling; low-power inference; sensor networks")

doc.add_heading("Abstract", level=1)
doc.add_paragraph(
    "Edge computing plays an important role in modern intelligent systems. In recent years, with the "
    "rapid development of artificial intelligence and the Internet of Things, the deployment of "
    "inference workloads on battery-powered devices has attracted extensive attention. In this paper, "
    "we propose an adaptive scheduling method for low-power edge inference in campus sensor networks. "
    "The method assigns inference tasks to sensor nodes according to their remaining energy and their "
    "observed queueing delay. We evaluate the method on 120 nodes deployed in three campus buildings "
    "over six months. The results show that the proposed method reduces the average inference latency "
    "from 412 ms to 268 ms and lowers the deadline miss rate from 6.2% to 2.8%. The findings "
    "demonstrate the effectiveness of the proposed approach and provide useful insights for the design "
    "of future edge systems."
)

doc.add_heading("1 Introduction", level=1)
doc.add_paragraph(
    "In recent years, with the rapid development of artificial intelligence and the Internet of Things, "
    "edge computing has attracted extensive attention from both academia and industry. Edge computing "
    "plays an important role in modern intelligent systems. It is worth noting that edge computing is "
    "very important for many practical applications, and many researchers have studied this problem "
    "from different perspectives."
)
doc.add_paragraph(
    "Battery-powered sensor nodes are usually constrained in memory and in energy. On the testbed used "
    "in this study, every node provides 64 MB of RAM and draws between 8 mW and 34 mW depending on the "
    "duty cycle. Inference tasks arrive at a mean rate of 0.8 tasks per minute per node during teaching "
    "hours, and each task must complete within 500 ms to be useful for the occupancy-monitoring "
    "application described in Section 3."
)
doc.add_paragraph(
    "The contributions of this paper are as follows. First, we formulate the inference scheduling "
    "problem as an energy-constrained deadline problem. Second, we propose a lightweight scheduler that "
    "requires no offline training. Third, we report a six-month deployment on a campus testbed. These "
    "contributions are significant and provide a solid foundation for future work."
)

doc.add_heading("1.1 Background", level=2)
doc.add_paragraph(
    "Edge computing has become a key technology for many applications. Edge computing plays an "
    "important role in modern intelligent systems. Many studies have shown that edge computing can "
    "improve the performance of intelligent applications, although the exact conditions under which "
    "these improvements appear are rarely discussed."
)
doc.add_paragraph(
    "Sensor networks in campus buildings generate continuous streams of occupancy, temperature and "
    "acoustic measurements. The occupancy stream used here is sampled once per second per room, and the "
    "raw stream is aggregated into 30-second windows before inference."
)

doc.add_heading("1.2 Research Questions", level=2)
doc.add_paragraph(
    "This study addresses three research questions. RQ1 asks whether energy-aware task placement "
    "reduces deadline misses under bursty arrivals. RQ2 asks how much energy per inference can be saved "
    "without increasing latency. RQ3 asks whether the scheduler remains stable when nodes join and "
    "leave the network during a semester."
)

doc.add_heading("2 Related Work", level=1)
doc.add_paragraph(
    "A large body of literature has studied task offloading in edge environments [1]. Many authors "
    "argue that offloading improves latency and energy efficiency [2]. Chen et al. (2022) compare "
    "several heuristics on a small testbed and report gains of up to 20% [3]. However, most of this "
    "work assumes stable network conditions and does not consider the energy state of individual nodes "
    "in detail."
)
doc.add_paragraph(
    "Reinforcement-learning schedulers have also been proposed [4]. These methods can adapt to changing "
    "workloads, but they require training data that is often unavailable in small deployments, and their "
    "behaviour is difficult to explain to operators. The relationship between these methods and the "
    "proposed approach is therefore complementary rather than competitive, and both directions are "
    "important for the development of the field."
)

doc.add_heading("3 Method", level=1)
doc.add_heading("3.1 System Model", level=2)
doc.add_paragraph(
    "We model each node as a single-server queue with an energy budget. Tasks arrive according to a "
    "Poisson process with rate 0.8 tasks per minute, service time is drawn from a measured distribution "
    "with mean 180 ms, and the deadline is 500 ms. A node is considered unavailable when its remaining "
    "energy falls below 15% of capacity."
)
doc.add_heading("3.2 Deadline-Aware Round Robin", level=2)
doc.add_paragraph(
    "The proposed scheduler, Deadline-Aware Round Robin (DARR), assigns each arriving task to the "
    "eligible node with the smallest value of estimated delay divided by remaining energy. Ties are "
    "broken by node identifier. The scheduler recomputes its estimate every 30 seconds and runs on a "
    "gateway with a quad-core processor and 4 GB of RAM."
)
doc.add_heading("3.3 Experimental Setup", level=2)
doc.add_paragraph(
    "The deployment covered 120 nodes in three campus buildings from March to August 2024. We compared "
    "DARR with two baselines: static round robin and a greedy latency-first policy. Each configuration "
    "ran for four weeks, and the reported values are means over the full period. Latency was measured "
    "at the gateway, and energy per inference was measured with an inline power monitor at 10 Hz."
)

doc.add_heading("4 Results", level=1)
doc.add_paragraph("Table 1 summarises the main measurements for the three policies.")
table = doc.add_table(rows=4, cols=3)
table.style = "Table Grid"
rows = [
    ("Policy", "Mean latency (ms)", "Energy per inference (mJ)"),
    ("Static round robin", "412", "21.4"),
    ("Greedy latency-first", "331", "19.8"),
    ("DARR", "268", "17.9"),
]
for row, values in zip(table.rows, rows):
    for cell, value in zip(row.cells, values):
        cell.text = value

doc.add_paragraph(
    "DARR reduced mean latency by 35% relative to static round robin and lowered energy per inference "
    "from 21.4 mJ to 17.9 mJ. The deadline miss rate fell from 6.2% to 2.8%. The greedy policy reached "
    "331 ms and 19.8 mJ, which places it between the two other configurations on both metrics."
)
doc.add_paragraph(
    "The results clearly demonstrate the superiority of the proposed method and show that it is "
    "significantly better than all baselines in every scenario. This confirms that energy-aware "
    "scheduling is the right direction for edge inference. It is worth noting that the proposed method "
    "is very effective and has great potential for real-world deployment [citation needed]."
)
doc.add_paragraph(
    "We also observed that the benefit of DARR was larger in Building B, where the load per node was "
    "highest. In Building C the difference between DARR and the greedy policy was 22 ms, which is "
    "within the range of run-to-run variation measured during the pilot week."
)

doc.add_heading("5 Discussion", level=1)
doc.add_paragraph(
    "The experimental results show that the proposed method is effective. Edge computing plays an "
    "important role in modern intelligent systems, and scheduling is a key problem in this area. The "
    "findings of this study are consistent with those reported in previous work, and they provide "
    "useful guidance for practitioners who design similar systems."
)
doc.add_paragraph(
    "Several limitations should be acknowledged. The deployment covered a single campus, and the "
    "occupancy stream came from one sensor family. Nodes in Building C were powered from mains outlets "
    "during two of the four weeks, so the energy figures for that building reflect a mixed power supply. "
    "We did not evaluate the scheduler under adversarial workloads or with models larger than 12 MB."
)

doc.add_heading("6 Conclusion", level=1)
doc.add_paragraph(
    "In this paper, we proposed an adaptive scheduling method for low-power edge inference in campus "
    "sensor networks. The method assigns inference tasks to sensor nodes according to their remaining "
    "energy and their observed queueing delay. We evaluated the method on 120 nodes deployed in three "
    "campus buildings over six months. The results show that the proposed method reduces the average "
    "inference latency from 412 ms to 268 ms and lowers the deadline miss rate from 6.2% to 2.8%."
)
doc.add_paragraph(
    "Future work will extend the scheduler to heterogeneous accelerators and will study its behaviour "
    "under longer deployment periods. Overall, the study shows that careful scheduling can improve both "
    "latency and energy use, and it opens several directions for further research."
)

doc.add_heading("References", level=1)
for ref in [
    "[1] A. Example, B. Sample. Task offloading in edge environments. Journal of Example Systems, 2020.",
    "[2] C. Sample, D. Placeholder. Energy-aware scheduling for embedded devices. Proc. Example Conf., 2021.",
    "[3] E. Chen, F. Wang. Heuristic comparison on a small testbed. Example Transactions, 2022.",
    "[4] G. Template. Reinforcement learning for edge scheduling. Example Letters, 2023.",
]:
    doc.add_paragraph(ref)

doc.core_properties.title = "Adaptive Scheduling for Low-Power Edge Inference in Campus Sensor Networks"
doc.core_properties.author = "Test Fixture Author"

doc.save(OUT)
print(f"written: {OUT}")
