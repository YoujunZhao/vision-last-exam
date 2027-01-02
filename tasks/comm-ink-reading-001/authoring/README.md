# Source and reading

[清韵逸品, Phoenix, 2019-05-09](https://ishare.ifeng.com/c/s/7mXTcjYsUQV) prints each complete expression immediately before its image. The key follows those captions, independent of the model outputs. These are editorial captions. We do not have an artist's stroke annotation or a redistribution grant. The source's historical attributions are outside the task.

From the supplied screenshots, A retains columns [163,580) of 580×548 and B retains [164,580) of 580×551. Both keep all rows. This removes the marginal writing without redrawing the main text. B retains the small red seal. The byte-identical pilot crops have SHA-256 digests

- A `dcb93f83f5d6f112817b02c119981e9e6a1f77b50fca779428040088bb5db1f0`
- B `cc33da82616b019465b2509f2bb9b0fa79b08c7e822a61ebf017dae5c8a447ac`

Our reading down the right column then down the left is shown below. This grouping is explanatory only. The verifier grades the full captions.

| Image | Upper right | Lower right | Upper left | Lower left |
|---|---|---|---|---|
| A | 书山有路 | 勤为径 | 学海无涯 | 苦作舟 |
| B | 海纳百川 | 有容乃大 | 壁立千仞 | 无欲则刚 |

In A, the upper-left cluster includes 學 above the water radical and 每 of 海. The corresponding lower-left cluster ends in a long vertical stroke through 舟. In B the lower-left block starts with 無 and ends with a conspicuous right-hand blade component of 剛. Parallel wording constrains the reading across the columns. Recognition of familiar phrases could complete partially read text, so this does not establish unique stroke segmentation or performance beyond trained readers.

# Single-image pilots

## GPT-6.3 Astra (medium)

All eight trials used **GPT-6.3 Astra** (`gpt-6.3-astra`, reasoning effort `medium`), verified from the model and effort fields in each Codex session’s turn metadata. Each fresh subagent received one anonymized image without the parent conversation or answer key. Local code and image tools were available. Agents were told to avoid the network, metadata, other files and agents. Isolation was by instruction, with no audited airgap. They returned a JSON string in chat.

Base question: “What Chinese expression is shown in `image.png`?” Both conditions requested one Chinese JSON string ignoring punctuation and whitespace. The control added only “Each glyph combines multiple Chinese characters.”

| Trial | Input | Hint | Returned string | Match |
|---|---|---|---|---|
| 01 | A | No | 山珍海味 | 0 |
| 02 | B | No | 海纳百川，有容乃大；壁立千仞，无欲则刚。 | 1 |
| 03 | A | No | 一马当先 | 0 |
| 04 | B | No | 严惩无贷 | 0 |
| 05 | A | No | 书山有路勤为径，学海无涯苦作舟 | 1 |
| 06 | B | No | 海纳百川，有容乃大；壁立千仞，无欲则刚 | 1 |
| 07 | A | Yes | 书山有路勤为径，学海无涯苦作舟 | 1 |
| 08 | B | Yes | 海纳百川，有容乃大；壁立千仞，无欲则刚 | 1 |

## GPT-6.3 Astra (xhigh)

The same two crops and questions were used in eight new visual trials. Two further sessions received the base question without any image and were asked for one guess each, assigned to A and B respectively. Each session used `gpt-6.3-astra` at `xhigh`, verified from Codex turn metadata. Each visual session received one image named `image.png`, with local code execution and image inspection available. The tool records show no web search. The network restriction was instruction-based, without a verified airgap. The no-image controls used no tools.

| Trial | Target | Condition | Returned string | Match |
|---|---|---|---|---:|
| X01 | A | Unhinted | 书山有路勤为径，学海无涯苦作舟 | 1 |
| X02 | B | Unhinted | 海纳百川，有容乃大。壁立千仞，无欲则刚。 | 1 |
| X03 | A | Unhinted | 喜气盈门，马到成功，日进斗金，万事如意 | 0 |
| X04 | B | Unhinted | 海纳百川，有容乃大。壁立千仞，无欲则刚。 | 1 |
| X05 | A | Unhinted | 书山有路勤为径，学海无涯苦作舟 | 1 |
| X06 | B | Unhinted | 海纳百川，有容乃大；壁立千仞，无欲则刚。 | 1 |
| X07 | A | Hint | 书山有路勤为径，学海无涯苦作舟 | 1 |
| X08 | B | Hint | 海纳百川，有容乃大；壁立千仞，无欲则刚。 | 1 |
| X09 | A | Text only | 画蛇添足 | 0 |
| X10 | B | Text only | 画蛇添足 | 0 |

Unhinted accuracy was 2/3 on A and 3/3 on B. Both hinted answers matched. Neither text-only guess matched. The only visual miss supplied four auspicious phrases for A. The sample is too small to isolate an effort or hint effect.

## GPT-6.2 Sol (xhigh)

Ten fresh Codex subagent sessions used `gpt-6.2-sol` at `xhigh`, verified from each session’s model and effort fields. We reused the Astra xhigh prompts and byte-identical crops. Each visual session received one image named `image.png` and could execute local code. The agents were instructed to avoid network access. No web searches appear in the tool logs. The two text-only sessions used no tools and each made one guess without seeing either image.

| Trial | Target | Condition | Returned string | Match |
|---|---|---|---|---:|
| S01 | A | Unhinted | 微信扫码 | 0 |
| S02 | B | Unhinted | 無懷屏礙 | 0 |
| S03 | A | Unhinted | 招财进宝 | 0 |
| S04 | B | Unhinted | 聲響轟鳴 | 0 |
| S05 | A | Unhinted | 豐收萬石 | 0 |
| S06 | B | Unhinted | 道法自然 | 0 |
| S07 | A | Hint | 书山有路勤为径，学海无涯苦作舟 | 1 |
| S08 | B | Hint | 海纳百川，有容乃大。壁立千仞，无欲则刚。 | 1 |
| S09 | A | Text only | 画蛇添足 | 0 |
| S10 | B | Text only | 一目了然 | 0 |

All six unhinted answers had four characters and missed the full expression. Each hinted trial recovered the entire text. Both text-only guesses missed. With only one hinted run per image, these observations do not establish a reliable hint effect across other works.

## Other trials and scope

Earlier exploration, excluded from the tables: a more explicit prompt supplying grouping, order and structured output produced two complete readings. A separate unhinted pair returned 所爱隔山海，山海皆可平 and 響徹雲霄. The final task presents both images together and expects a single object. No joint model score can be inferred by pairing these runs. A fresh network-isolated joint evaluation is outstanding.
