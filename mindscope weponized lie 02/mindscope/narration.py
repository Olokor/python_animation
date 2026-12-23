"""Narration for MindScope Episode 1, split into sync segments.

Each segment gets a fixed *slot* (seconds) in the silent render. The slot is
a deliberately generous estimate of how long en-US-GuyNeural at +5% needs to
say the line. The render logs the exact frame each segment starts on, and
merge_voiceover.py drops the real TTS clip onto that timestamp.

gap = extra breathing room after the line (for emphasis / pauses).
"""
from __future__ import annotations

import re
from dataclasses import dataclass

WORDS_PER_SEC = 2.62   # GuyNeural @ +5% speaks ~2.75-2.95 w/s; stay conservative


@dataclass(frozen=True)
class Segment:
    sid: str
    text: str
    gap: float = 0.45
    slot_override: float | None = None
    wps: float = WORDS_PER_SEC

    @property
    def slot(self) -> float:
        if self.slot_override:
            return self.slot_override
        words = len(self.text.split())
        sentences = max(1, len(re.findall(r"[.?!:]", self.text)))
        commas = self.text.count(",") + self.text.count(";")
        est = words / self.wps + 0.32 * (sentences - 1) + 0.14 * commas + 0.35
        return round(max(est, 1.3), 2)


_RAW = {
    # ---------------------------------------------------------- Scene 1
    "s1": [
        ("s1_01", "Imagine waking up tomorrow morning and discovering that something you have believed for years was never actually true.", 0.7),
        ("s1_02", "The news you trusted was misleading.", 0.35),
        ("s1_03", "The statistics you shared were manipulated.", 0.35),
        ("s1_04", "The expert you listened to was not really an expert.", 0.8),
        ("s1_05", "And the most frightening part?", 1.0),
        ("s1_06", "You helped spread the information.", 1.2),
        ("s1_07", "Welcome to a world where information is everywhere, but knowing what is true has become increasingly difficult.", 0.8),
    ],
    # ---------------------------------------------------------- Scene 2
    "s2": [
        ("s2_01", "We have more access to information than any generation before us.", 0.4),
        ("s2_02", "A question that once required hours in a library can now be answered in seconds.", 0.7),
        ("s2_03", "But something interesting has happened.", 0.6),
        ("s2_04", "Having access to information does not automatically make us informed.", 0.5),
        ("s2_05", "And being informed does not necessarily mean we understand what we are looking at.", 0.9),
        ("s2_06", "In 2016, Oxford Dictionaries selected the expression 'post-truth' as its Word of the Year.", 0.5),
        ("s2_07", "It describes circumstances in which objective facts become less influential in shaping public opinion than appeals to emotions and personal beliefs.", 0.8),
        ("s2_08", "Think about that for a moment.", 1.4),
        ("s2_09", "What happens when someone believes a claim not because the evidence supports it, but because the claim makes them feel something?", 0.7),
        ("s2_10", "What happens when a person's preferred explanation becomes more important than what actually happened?", 0.7),
        ("s2_11", "That is the problem at the heart of the post-truth era.", 1.0),
    ],
    # ---------------------------------------------------------- Scene 3
    "s3": [
        ("s3_01", "Not every false belief is dangerous.", 0.5),
        ("s3_02", "A child might believe that a fictional character is real. Someone might believe that a particular lucky shirt helps them win.", 0.6),
        ("s3_03", "But a false belief becomes much more dangerous when it influences real decisions, especially when it is held with unquestioning confidence.", 0.9),
        ("s3_04", "Daniel Levitin discusses an alarming example in his introduction.", 0.5),
        ("s3_05", "In 2016, a false conspiracy story claimed that a Washington, DC, pizzeria was operating a child sex-trafficking operation connected to prominent political figures.", 0.6),
        ("s3_06", "The story was completely unsupported.", 0.6),
        ("s3_07", "But it spread online.", 0.4),
        ("s3_08", "A man named Edgar Welch travelled hundreds of miles to investigate the allegation himself.", 0.5),
        ("s3_09", "On December 4, 2016, he entered the restaurant and fired a weapon.", 1.0),
        ("s3_10", "Fortunately, nobody was injured.", 1.2),
        ("s3_11", "Consider what happened.", 0.6),
        ("s3_12", "A fabricated story moved from an online claim to a person's belief, and from that belief to a real-world act of violence.", 0.8),
        ("s3_13", "This is what makes weaponized lies so frightening.", 0.6),
        ("s3_14", "The danger is not simply that someone reads something false.", 0.4),
        ("s3_15", "The danger is what happens when they become absolutely convinced that it must be true.", 1.0),
    ],
    # ---------------------------------------------------------- Scene 4
    "s4": [
        ("s4_01", "Imagine seeing two websites.", 0.4),
        ("s4_02", "The first belongs to a professional research organization. It has carefully documented sources and a transparent methodology.", 0.4),
        ("s4_03", "The second was created by someone who wants you to believe a fabricated story.", 0.5),
        ("s4_04", "But both websites look almost identical.", 0.4),
        ("s4_05", "They have professional designs, attractive graphics, official-looking logos and convincing headlines.", 0.5),
        ("s4_06", "Which one would you trust?", 1.4),
        ("s4_07", "This is one of the problems Levitin highlights.", 0.4),
        ("s4_08", "In the past, unreliable information might have looked obviously different from a professionally produced newspaper or book.", 0.4),
        ("s4_09", "The Internet changed that.", 0.8),
        ("s4_10", "A website can look authoritative without being authoritative.", 0.6),
        ("s4_11", "A beautifully designed chart can contain misleading information.", 0.6),
        ("s4_12", "A confident speaker can be completely wrong.", 0.6),
        ("s4_13", "And a post shared thousands of times can still be false.", 0.9),
        ("s4_14", "Appearance is not evidence.", 0.5),
        ("s4_15", "Popularity is not proof.", 0.5),
        ("s4_16", "Confidence is not expertise.", 1.2),
    ],
    # ---------------------------------------------------------- Scene 5
    "s5": [
        ("s5_01", "Why do false stories spread so easily?", 0.6),
        ("s5_02", "One reason is that information no longer needs to pass through a small number of traditional gatekeepers before reaching millions of people.", 0.6),
        ("s5_03", "Anyone can publish.", 0.25),
        ("s5_04", "Anyone can share.", 0.25),
        ("s5_05", "Anyone can make an ordinary-looking website or video.", 0.7),
        ("s5_06", "Levitin describes how misinformation can become intertwined with genuine information online.", 0.5),
        ("s5_07", "It can move from one person to another, across different platforms and communities.", 0.5),
        ("s5_08", "And sometimes, the people spreading it do not even know it is false.", 0.9),
        ("s5_09", "His introduction also discusses the economic incentives behind fabricated online stories.", 0.5),
        ("s5_10", "In the example of fake-news websites operating from Veles, Macedonia, publishers could generate advertising revenue from attention and clicks.", 0.6),
        ("s5_11", "In other words, a misleading story could become financially rewarding.", 0.6),
        ("s5_12", "This creates a troubling incentive.", 0.4),
        ("s5_13", "The more attention a story attracts, the more profitable it may become.", 0.5),
        ("s5_14", "And attention does not always reward accuracy.", 0.8),
    ],
    # ---------------------------------------------------------- Scene 6
    "s6": [
        ("s6_01", "But why are human beings so vulnerable to misinformation in the first place?", 0.5),
        ("s6_02", "The answer is partly connected to the way we think.", 0.5),
        ("s6_03", "Humans are social creatures.", 0.3),
        ("s6_04", "We learn from other people.", 0.3),
        ("s6_05", "We rely on recommendations, shared experiences, trusted voices and the knowledge of those around us.", 0.5),
        ("s6_06", "This is incredibly useful.", 0.5),
        ("s6_07", "Imagine having to independently verify every single thing you encounter in life.", 0.4),
        ("s6_08", "It would be exhausting.", 0.8),
        ("s6_09", "But the same tendency that helps us learn from others can also make us vulnerable to false information.", 0.7),
        ("s6_10", "Levitin also points out that our brains are excellent storytelling machines.", 0.4),
        ("s6_11", "Give someone an unusual claim, and the human mind can begin constructing explanations for how it might be true.", 0.5),
        ("s6_12", "But an explanation is not the same thing as evidence.", 0.8),
        ("s6_13", "Something can sound convincing without being supported by facts.", 0.5),
        ("s6_14", "And something can fit beautifully into our existing beliefs while still being completely wrong.", 1.0),
    ],
    # ---------------------------------------------------------- Scene 7
    "s7": [
        ("s7_01", "Let's consider an important distinction.", 0.5),
        ("s7_02", "Everyone is entitled to an opinion.", 0.4),
        ("s7_03", "You can prefer one political candidate over another.", 0.3),
        ("s7_04", "You can believe one business strategy is better than another.", 0.3),
        ("s7_05", "You can have your own interpretation of a particular event.", 0.6),
        ("s7_06", "But facts are different.", 0.8),
        ("s7_07", "A fact is not made true simply because someone believes it.", 0.6),
        ("s7_08", "Two people can interpret the same evidence differently.", 0.4),
        ("s7_09", "Reasonable people can disagree about the meaning of that evidence.", 0.6),
        ("s7_10", "But when a claim has no factual support, repeating it more confidently does not make it true.", 0.9),
        ("s7_11", "This is why critical thinking matters.", 0.5),
        ("s7_12", "It teaches us to separate what we know from what we assume.", 0.5),
        ("s7_13", "It encourages us to examine the evidence rather than simply accepting the conclusion.", 0.9),
    ],
    # ---------------------------------------------------------- Scene 8
    "s8": [
        ("s8_01", "So, how do we defend ourselves?", 0.6),
        ("s8_02", "The first step is not to believe everything.", 0.3),
        ("s8_03", "But it is also not to disbelieve everything.", 0.6),
        ("s8_04", "Critical thinking does not mean becoming suspicious of every statement or rejecting every expert.", 0.4),
        ("s8_05", "It means learning to distinguish between claims that have evidence and claims that do not.", 0.6),
        ("s8_06", "When you encounter an interesting claim, pause.", 0.8),
        ("s8_07", "Ask yourself:", 0.4),
        ("s8_08", "Who is making this claim?", 0.7),
        ("s8_09", "What evidence supports it?", 0.7),
        ("s8_10", "Where did the information come from?", 0.6),
        ("s8_11", "Can I independently verify it?", 0.6),
        ("s8_12", "Are there alternative explanations?", 0.6),
        ("s8_13", "What information might be missing?", 0.6),
        ("s8_14", "And perhaps most importantly:", 0.5),
        ("s8_15", "What if I am wrong?", 1.4),
        ("s8_16", "That last question introduces one of the most important ideas in Levitin's introduction: intellectual humility.", 0.5),
        ("s8_17", "The willingness to admit that you do not know everything.", 0.5),
        ("s8_18", "Because if you believe you already know everything, there is very little left for you to learn.", 0.5),
        ("s8_19", "But when you recognize the limits of your knowledge, you create room for discovery.", 1.0),
    ],
    # ---------------------------------------------------------- Scene 9
    "s9": [
        ("s9_01", "We live in an extraordinary age.", 0.4),
        ("s9_02", "We can access more knowledge than ever before.", 0.5),
        ("s9_03", "But the ability to find information is not the same as the ability to evaluate it.", 0.7),
        ("s9_04", "The future will not simply belong to those who know the most.", 0.4),
        ("s9_05", "It will belong to those who know how to question, investigate, evaluate and learn.", 0.8),
        ("s9_06", "Over the coming episodes, we will explore how numbers can mislead us, how arguments can manipulate us, how scientific reasoning helps us understand the world, and how we can become better thinkers.", 0.7),
        ("s9_07", "Because in a world full of information, the ability to recognize the truth is one of the most valuable skills you can develop.", 0.9),
        ("s9_08", "Don't just believe what you see.", 0.5),
        ("s9_09", "Learn how to think about what you see.", 1.2),
        ("s9_10", "This is MindScope.", 0.6),
        ("s9_11", "Explore Ideas. Understand the World.", 1.0),
    ],
}

SEGMENTS: dict[str, Segment] = {}
ORDER: list[str] = []
for _scene, _items in _RAW.items():
    for _sid, _text, _gap in _items:
        SEGMENTS[_sid] = Segment(_sid, _text, _gap)
        ORDER.append(_sid)


def scene_segments(prefix: str) -> list[Segment]:
    return [SEGMENTS[s] for s in ORDER if s.startswith(prefix + "_")]


if __name__ == "__main__":
    total = 0.0
    for s in ORDER:
        seg = SEGMENTS[s]
        total += seg.slot + seg.gap
    print(f"{len(ORDER)} segments, narration slots+gaps = {total/60:.2f} min")
