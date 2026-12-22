# 判断包 01 / Judging pack 01

chunk-0001 – chunk-0012，12 段，6125 字。
每段都要在 results-01.json 里填 aigcValue（0–1，低值也要填）、verdict、sensitivity、reason、signals。

## chunk-0001 · Abstract · abstract · en
- 风险信号：泛化套话:crucial role
- 命中片段：泛化套话:crucial role「plays an important role」
- 缓和信号：具体证据:实验指标、定量结果支撑

Edge computing plays an important role in modern intelligent systems. In recent years, with the rapid development of artificial intelligence and the Internet of Things, the deployment of inference workloads on battery-powered devices has attracted extensive attention. In this paper, we propose an adaptive scheduling method for low-power edge inference in campus sensor networks. The method assigns inference tasks to sensor nodes according to their remaining energy and their observed queueing delay. We evaluate the method on 120 nodes deployed in three campus buildings over six months. The results show that the proposed method reduces the average inference latency from 412 ms to 268 ms and lowers the deadline miss rate from 6.2% to 2.8%. The findings demonstrate the effectiveness of the proposed approach and provide useful insights for the design of future edge systems.

## chunk-0002 · 1 Introduction · introduction · en
- 风险信号：模板表达:It is worth noting、泛化套话:crucial role
- 命中片段：模板表达:It is worth noting「It is worth noting that」；泛化套话:crucial role「plays an important role」
- 缓和信号：具体证据:实验指标、具体证据:模型或方法名

In recent years, with the rapid development of artificial intelligence and the Internet of Things, edge computing has attracted extensive attention from both academia and industry. Edge computing plays an important role in modern intelligent systems. It is worth noting that edge computing is very important for many practical applications, and many researchers have studied this problem from different perspectives.
Battery-powered sensor nodes are usually constrained in memory and in energy. On the testbed used in this study, every node provides 64 MB of RAM and draws between 8 mW and 34 mW depending on the duty cycle. Inference tasks arrive at a mean rate of 0.8 tasks per minute per node during teaching hours, and each task must complete within 500 ms to be useful for the occupancy-monitoring application described in Section 3.

## chunk-0003 · 1 Introduction · introduction · en
- 风险信号：模板表达:Firstly/Secondly/Finally、句式节奏过于均匀
- 命中片段：模板表达:Firstly/Secondly/Finally「First, we formul…training. Third,」

The contributions of this paper are as follows. First, we formulate the inference scheduling problem as an energy-constrained deadline problem. Second, we propose a lightweight scheduler that requires no offline training. Third, we report a six-month deployment on a campus testbed. These contributions are significant and provide a solid foundation for future work.

## chunk-0004 · 1 Introduction › 1.1 Background · related_work · en
- 风险信号：泛化套话:crucial role
- 命中片段：泛化套话:crucial role「plays an important role」

Edge computing has become a key technology for many applications. Edge computing plays an important role in modern intelligent systems. Many studies have shown that edge computing can improve the performance of intelligent applications, although the exact conditions under which these improvements appear are rarely discussed.
Sensor networks in campus buildings generate continuous streams of occupancy, temperature and acoustic measurements. The occupancy stream used here is sampled once per second per room, and the raw stream is aggregated into 30-second windows before inference.

## chunk-0005 · 1 Introduction › 1.2 Research Questions · introduction · en
- 风险信号：句式节奏过于均匀、句首重复:rq
- 缓和信号：具体证据:模型或方法名、领域方法细节

This study addresses three research questions. RQ1 asks whether energy-aware task placement reduces deadline misses under bursty arrivals. RQ2 asks how much energy per inference can be saved without increasing latency. RQ3 asks whether the scheduler remains stable when nodes join and leave the network during a semester.

## chunk-0006 · 2 Related Work · related_work · en
- 缓和信号：具体证据:引用编号、具体证据:实验指标、定量结果支撑

A large body of literature has studied task offloading in edge environments [1]. Many authors argue that offloading improves latency and energy efficiency [2]. Chen et al. (2022) compare several heuristics on a small testbed and report gains of up to 20% [3]. However, most of this work assumes stable network conditions and does not consider the energy state of individual nodes in detail.
Reinforcement-learning schedulers have also been proposed [4]. These methods can adapt to changing workloads, but they require training data that is often unavailable in small deployments, and their behaviour is difficult to explain to operators. The relationship between these methods and the proposed approach is therefore complementary rather than competitive, and both directions are important for the development of the field.

## chunk-0007 · 3 Method › 3.1 System Model · methods · en
- 缓和信号：具体证据:实验指标

We model each node as a single-server queue with an energy budget. Tasks arrive according to a Poisson process with rate 0.8 tasks per minute, service time is drawn from a measured distribution with mean 180 ms, and the deadline is 500 ms. A node is considered unavailable when its remaining energy falls below 15% of capacity.

## chunk-0008 · 3 Method › 3.2 Deadline-Aware Round Robin · methods · en
- 缓和信号：具体证据:实验指标、具体证据:模型或方法名、领域方法细节

The proposed scheduler, Deadline-Aware Round Robin (DARR), assigns each arriving task to the eligible node with the smallest value of estimated delay divided by remaining energy. Ties are broken by node identifier. The scheduler recomputes its estimate every 30 seconds and runs on a gateway with a quad-core processor and 4 GB of RAM.

## chunk-0009 · 3 Method › 3.3 Experimental Setup · results · en
- 风险信号：句式节奏过于均匀
- 缓和信号：具体证据:实验指标、具体证据:模型或方法名、具体证据:实验结果表述

The deployment covered 120 nodes in three campus buildings from March to August 2024. We compared DARR with two baselines: static round robin and a greedy latency-first policy. Each configuration ran for four weeks, and the reported values are means over the full period. Latency was measured at the gateway, and energy per inference was measured with an inline power monitor at 10 Hz.

## chunk-0010 · 4 Results · results · en
- 风险信号：模板表达:It is worth noting、句式节奏过于均匀
- 命中片段：模板表达:It is worth noting「It is worth noting that」
- 缓和信号：具体证据:实验指标、具体证据:模型或方法名、具体证据:实验结果表述、定量结果支撑

DARR reduced mean latency by 35% relative to static round robin and lowered energy per inference from 21.4 mJ to 17.9 mJ. The deadline miss rate fell from 6.2% to 2.8%. The greedy policy reached 331 ms and 19.8 mJ, which places it between the two other configurations on both metrics.
The results clearly demonstrate the superiority of the proposed method and show that it is significantly better than all baselines in every scenario. This confirms that energy-aware scheduling is the right direction for edge inference. It is worth noting that the proposed method is very effective and has great potential for real-world deployment [citation needed].
We also observed that the benefit of DARR was larger in Building B, where the load per node was highest. In Building C the difference between DARR and the greedy policy was 22 ms, which is within the range of run-to-run variation measured during the pilot week.

## chunk-0011 · 5 Discussion · discussion · en
- 风险信号：泛化套话:crucial role
- 命中片段：泛化套话:crucial role「plays an important role」
- 缓和信号：具体证据:实验指标

The experimental results show that the proposed method is effective. Edge computing plays an important role in modern intelligent systems, and scheduling is a key problem in this area. The findings of this study are consistent with those reported in previous work, and they provide useful guidance for practitioners who design similar systems.
Several limitations should be acknowledged. The deployment covered a single campus, and the occupancy stream came from one sensor family. Nodes in Building C were powered from mains outlets during two of the four weeks, so the energy figures for that building reflect a mixed power supply. We did not evaluate the scheduler under adversarial workloads or with models larger than 12 MB.

## chunk-0012 · 6 Conclusion · conclusion · en
- 风险信号：句式节奏过于均匀
- 缓和信号：具体证据:实验指标、定量结果支撑

In this paper, we proposed an adaptive scheduling method for low-power edge inference in campus sensor networks. The method assigns inference tasks to sensor nodes according to their remaining energy and their observed queueing delay. We evaluated the method on 120 nodes deployed in three campus buildings over six months. The results show that the proposed method reduces the average inference latency from 412 ms to 268 ms and lowers the deadline miss rate from 6.2% to 2.8%.
Future work will extend the scheduler to heterogeneous accelerators and will study its behaviour under longer deployment periods. Overall, the study shows that careful scheduling can improve both latency and energy use, and it opens several directions for further research.
