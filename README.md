# tale-weaver

一个教 AI agent写中文长篇小说的 skill。

骗你的，如果有人愿意读，按照其中的规范做，这个 skill 也能教人怎么写小说。

对 AI agent来说，长篇小说真正难的地方不是文笔，是记忆力。第 80 章主角用的剑是第 12 章捡的，反派三个月前埋了颗钉子，男女主上一次见面时还在吵架。这些信息散在几十万字里，老作者都可能写丢，AI agent的上下文更装不住—当然，如果你换个会话，它连第 1 章写了什么都不知道。

这个skill 的目的就是让 agent 对小说整体有记忆，有概念。项目目录下会生成一个 covenant 文件夹，人物档案、关系图谱、伏笔台账、时间线、术语表、道具链、数值台账，一个文件管一件事。AI agent动笔前先读这些文件恢复上下文，写完一章就把发生的事回写进去；每卷结束再用正文原文对账校准，谁和谁打架一目了然。就这样，换会话、换工具、隔三天再写，人物和情节都不会跑偏。

尺度是立项时可配置项（露骨程度低/中，低=亲密留白，中=点到为止），按项目总览执行。

## 具体一点？

记人设。每个角色有一张档案卡，外貌、性格、语言指纹、目标，外加一份"当前状态"：伤好了没有、东西在不在身上、上一章最后是什么情绪。写新章前先看卡，写完更新卡。角色不会凭空满血复活。

记伏笔。台账里每颗种子都抄了埋设处的原文，标着计划回收章。回收时对着种子原文写呼应，收错线会被抓出来。哪条线埋了十几章没动静，跨章检查会把它拎到台面上。

记时间、称谓、道具、数值。每章至少一个时间锚点，相邻章节必须接得上；同一个概念全书只许一个叫法；关键物品从出现到丢失全程登记；境界和金钱这类数字锁在 stats.md 里，正文数字跟它不一致就是 bug。

记张力和爽点。每章张力打 1-5 分，有评分标尺压着，防止自我打分越打越高；连续三章平淡会报警，卷末前必须拉到峰值。

记考据。历史或现实题材，涉及真实地名、人物、制度，立项时先联网查证再入库。偏离史实的改动显式标注，不背考据错误的锅。

记标点和字数。全角标点规范附正误对照表；字数有脚本实测，不靠感觉。

## 安装

它就是一个标准 Agent Skills 目录，凡是支持这个格式的工具都能加载。全局装一次：

```bash
mkdir -p ~/.agents/skills
ln -s /path/to/tale-weaver ~/.agents/skills/tale-weaver
```

各工具的默认位置：

| 工具        | 用户级目录                                     | 备注                                                         |
| ----------- | ---------------------------------------------- | ------------------------------------------------------------ |
| Opencode    | `~/.config/opencode/skills/`                 | 项目级用`.opencode/skill/`                                 |
| Claude Code | `~/.claude/skills/`                          | 项目级用`.claude/skills/`                                  |
| Codex       | `~/.agents/skills/`                          | 旧位置`~/.codex/skills` 仍认；仓库内放 `.agents/skills/` |
| Gemini CLI  | `~/.gemini/skills/` 或 `~/.agents/skills/` | 或运行`gemini skills link ./tale-weaver`                   |

`~/.agents/skills` 正在变成跨工具的通用位置，Codex、Gemini CLI 都会扫描。装完说一句"继续写"就行。

## 初始化（init）

所有工作从 init 开始，先搞清楚"我们到底在写什么"。有稿子走一条路，没稿子走另一条。

### 有稿子？直接让 agent 琢磨去吧。

把已有章节丢给它，AI agent通读正文，反推出整套公约。规则很硬：每条记录都标来源章、附原文摘录，正文没写的一律标"待确认"，不许编；正文自己前后打架的，单列出来交你裁决。最后给你一份评审清单，你确认了它才锁定。

稿子很长也没关系。百万字级别走分批流式：每批 5-10 章，批与批之间靠状态接力包衔接——上一批结束时的角色状态、活跃伏笔、时间线末尾会带进下一批。进度写进文件，中断了接着跑，不重头来。绝不把全书一次性塞进上下文，上下文再大也不该这么用。

### 没稿子？那就先和你聊聊呗，想写啥？

AI 像编辑一样找你聊，一次只问一个问题，每题附一个它能想出来的推荐答案，你采纳、修改、或者推翻都行。顺序按依赖来，题材没定不问力量体系细节，主角没定不问配角关系。每聊完一轮，它复述一遍定了什么，再问一句"我们假定了什么没写下来？"。你说"先写一章试试"，它立刻停，写。

### 不写小说也能用—试试看搞文学分析，但我自己其实也没谱

从skill 和 init 功能的设计角度来说，我是希望这个 skill 也能作为一个文学分析工具去用的—拿本书，丢进去 init，让它顺手出一份 analysis.md：人物弧光、关系动态、叙事结构、张力曲线、高频意象（连词汇疲劳都查）、伏笔健康度（埋了多少收了多少，哪些线头快发霉）、一致性审计（时间线打架、状态断裂、称谓漂移）。每条结论都能指回原文，事实和推断分开写，不硬套理论。

但是我确实没有好好试过这个能力，有兴趣的同学可以自行试验。

## 目录结构

```
tale-weaver/
├── SKILL.md                # 主技能：工作流（初始化→控制卡→写作→自检回写→对账归档）+ 铁律
├── prompt.md               # 写作指令核心：风格、对话、描写、色气、标点、连续性、字数
├── references/
│   ├── init.md             # 初始化双模式：反推设定卡（模式A）/ 访谈立项（模式B）+ 文学分析
│   ├── story-covenant.md   # 创作公约模板（10类过度提取摘要、道具链/数值台账）与维护规范
│   ├── continuity.md       # 章节控制卡、张力评分标尺、自检清单、对账机制、卷级归档、修复流程
│   └── punctuation.md      # 中文标点规范详解与正误对照
├── scripts/
│   └── count_chars.py      # 字数实测脚本（汉字口径 / --total 含标点、不计空白）
└── evals/
    ├── trigger-evals.json  # 触发评测集（31条）
    └── behavior-evals.md   # 行为评测集（10用例：回写闭环/伏笔呼应/对账不回滚/init 双模式等）
```

## 验证

完整工作流实测过：立项、连续写作、自检回写、卷末对账、init 全流程。评测集在 evals/ 目录，trigger-evals.json 管"该不该触发"，behavior-evals.md 管"触发之后做对没有"，新会话按准备-指令-断言流程回归。

## 致谢

本技能的设计参考了以下开源项目的思路（借鉴方法论，非复制代码）：

| 项目                                                                                                                         | 借鉴点                                                                               |
| ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| [Ddhjx-code/writeAgent](https://github.com/Ddhjx-code/writeAgent)                                                             | 文件即记忆架构；covenant 目录结构；逐章"规划→写作→审查→归档"闭环                  |
| [aeopress/novel-skills](https://github.com/aeopress/novel-skills)                                                             | 角色矩阵的已知/未知信息边界；伏笔台账（含回收节奏与老化检测）；章节 memo             |
| [narcooo/inkos](https://github.com/narcooo/inkos)（InkOS）                                                                    | 过度提取原则（摘要宁多勿漏）；consolidate 卷级归并；伏笔种子原文摘录；审计与写作分离 |
| [ZichenFrankFu/InkOctoBot](https://github.com/ZichenFrankFu/InkOctoBot)                                                       | 四层记忆与压缩降级；知识隔离；Evaluator 独立检测 + 定点重写                          |
| [jingtai123/Novel-Control-Station-Skill](https://github.com/jingtai123/Novel-Control-Station-Skill)                           | 文档驱动控盘：章节控制卡、动态状态回写                                               |
| [GonsonInter/novel-writer-workflow](https://github.com/GonsonInter/novel-writer-workflow)                                     | 跨章一致性四表（道具链/时间锚/术语表/关键数字）；分级修复                            |
| [Tomsawyerhu/Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill)                                   | 模块化拆分（SKILL.md 保持短小，专项知识下沉 references）                             |
| [howells/fiction](https://github.com/howells/fiction)（continuity agent）                                                     | 正文永远比摘要权威的对账原则；锚定条目的冲突裁决规则                                 |
| [Pratilipi Tales](https://tales.pratilipi.com/beyond-the-context-window-architecting-long-form-story-generation-8f3a3350255f) | 四层滚动记忆；章节生成 critique 循环                                                 |
| [penta2himajin/noveletary](https://github.com/penta2himajin/noveletary)                                                       | 结构性矛盾可确定性判定、作者为最终裁决者                                             |
| [wordflowlab/novel-writer-skills](https://github.com/wordflowlab/novel-writer-skills)                                         | 创作宪法先行；规格驱动；tracking 数据文件维护                                        |
| [danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills)                                                     | 设定即契约的思路（公约作为全书唯一事实来源，连续性可检查）                           |
| [binlee1990/novel-writer-skills](https://github.com/binlee1990/novel-writer-skills)                                           | 概要先行 + 分层上下文加载（全局/章节/细节三级）                                      |

具体落地：story-covenant.md 的人物档案与伏笔台账字段参考 writeAgent 与 novel-skills，摘要模板采用 InkOS 的过度提取原则；continuity.md 的 15 项写后自检清单融合 novel-audit 与 InkOS 审计的检查维度，对账机制（正文优先 + 锚定裁决）来自 howells/fiction 与 noveletary，卷级归档借鉴 InkOS 与 InkOctoBot；章节控制卡借鉴 Novel-Control-Station；道具链/数值台账与张力评分标尺为自研扩展。count_chars.py 为自研。

## 反馈

有 bug、有想法、或者它把你的主角写得像别人，欢迎提 issue。PR 同样欢迎，但其实我更建议 Fork，PR 我不一定有时间处理—而且一个 写小说的skill 嘛，搞成自己的不爽么？毕竟这个 skill 还是太 SFW 了（笑）
