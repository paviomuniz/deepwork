#!/usr/bin/env python3
"""
Generates v5 of the Final Project Presentation (.pptx) — Video Showcase Edition.
Aligned 100% with the Final Project Presentation rubric (15 slides, 10-15 min):
Title, Problem & Motivation, Project Walkthrough (Code, Notebook, Checkpoints,
Phase 4, 5 Showcase Tabs, Live Gradio Demo), Challenges & Limitations,
Solutions Implemented, Future Enhancements, References, and Course Reflection.
"""

import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE


def add_fitted_image(slide, img_path, left, top, max_width, max_height, border_color=None):
    """Insert an image preserving aspect ratio, centered inside (left, top, max_width, max_height)."""
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    aspect = w_px / h_px
    box_aspect = max_width / max_height

    if aspect >= box_aspect:
        width = max_width
        height = max_width / aspect
    else:
        height = max_height
        width = max_height * aspect

    x = left + (max_width - width) / 2
    y = top + (max_height - height) / 2

    if border_color is not None:
        pad = Inches(0.06)
        frame = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            x - pad,
            y - pad,
            width + 2 * pad,
            height + 2 * pad,
        )
        frame.fill.solid()
        frame.fill.fore_color.rgb = RGBColor(15, 23, 42)
        frame.line.color.rgb = border_color
        frame.line.width = Pt(1.5)

    slide.shapes.add_picture(img_path, x, y, width=width, height=height)


def build_presentation(output_path="presentation/MultiModal_Audio_Alignment_v5.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Consistent Palette & Typography (Max 2 fonts: Helvetica Neue + Menlo)
    FONT_MAIN = "Helvetica Neue"
    FONT_CODE = "Menlo"

    BG_COLOR = RGBColor(11, 15, 25)         # #0B0F19
    CARD_BG = RGBColor(22, 29, 47)          # #161D2F
    CARD_BORDER = RGBColor(40, 53, 85)      # #283555
    CODE_BG = RGBColor(15, 23, 42)          # #0F172A
    ACCENT_CYAN = RGBColor(56, 189, 248)    # #38BDF8
    ACCENT_INDIGO = RGBColor(129, 140, 248) # #818CF8
    ACCENT_GREEN = RGBColor(52, 211, 153)   # #34D399
    ACCENT_ROSE = RGBColor(251, 113, 133)   # #FB7185
    TEXT_PRIMARY = RGBColor(248, 250, 252)  # #F8FAFC
    TEXT_MUTED = RGBColor(148, 163, 184)    # #94A3B8

    TOTAL_SLIDES = 15

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.fill.background()
        return bg

    def add_header(slide, tag_text, title_text, slide_num, category="FINAL PROJECT"):
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.42), Inches(9.5), Inches(0.32))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = f"{category.upper()}  •  {tag_text.upper()}"
        p_tag.font.name = FONT_MAIN
        p_tag.font.size = Pt(11)
        p_tag.font.bold = True
        p_tag.font.color.rgb = ACCENT_CYAN

        num_box = slide.shapes.add_textbox(Inches(10.5), Inches(0.42), Inches(2.0), Inches(0.32))
        tf_num = num_box.text_frame
        p_num = tf_num.paragraphs[0]
        p_num.text = f"SLIDE {slide_num} / {TOTAL_SLIDES}"
        p_num.alignment = PP_ALIGN.RIGHT
        p_num.font.name = FONT_MAIN
        p_num.font.size = Pt(11)
        p_num.font.bold = True
        p_num.font.color.rgb = TEXT_MUTED

        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.76), Inches(11.733), Inches(0.75))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = FONT_MAIN
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_PRIMARY

    def add_card(slide, left, top, width, height, title, content_bullets,
                 border_color=CARD_BORDER, header_color=ACCENT_INDIGO, formula=None, font_size=12.5):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = CARD_BG
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.22)
        tf.margin_bottom = Inches(0.20)

        p_head = tf.paragraphs[0]
        p_head.text = title
        p_head.font.name = FONT_MAIN
        p_head.font.size = Pt(15)
        p_head.font.bold = True
        p_head.font.color.rgb = header_color
        p_head.space_after = Pt(8)

        if formula:
            p_form = tf.add_paragraph()
            p_form.text = formula
            p_form.font.name = FONT_MAIN
            p_form.font.size = Pt(11)
            p_form.font.bold = True
            p_form.font.color.rgb = ACCENT_CYAN
            p_form.space_after = Pt(10)

        for bullet in content_bullets:
            p = tf.add_paragraph()
            p.text = f"•  {bullet}"
            p.font.name = FONT_MAIN
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_PRIMARY
            p.space_after = Pt(7)

    def add_code_card(slide, left, top, width, height, title, code_text,
                      border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=9.5):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = CODE_BG
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.22)
        tf.margin_right = Inches(0.22)
        tf.margin_top = Inches(0.18)
        tf.margin_bottom = Inches(0.18)

        p_head = tf.paragraphs[0]
        p_head.text = title
        p_head.font.name = FONT_MAIN
        p_head.font.size = Pt(13)
        p_head.font.bold = True
        p_head.font.color.rgb = header_color
        p_head.space_after = Pt(6)

        for line in code_text.strip("\n").split("\n"):
            p = tf.add_paragraph()
            p.text = line
            p.font.name = FONT_CODE
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_PRIMARY
            p.space_after = Pt(1.5)

    def set_speaker_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # =========================================================================
    # SLIDE 1: Title Slide (Project Title + Group Members)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    title_box = s1.shapes.add_textbox(Inches(0.9), Inches(1.1), Inches(11.5), Inches(2.2))
    tf1 = title_box.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "Neural Oral Bible Translation"
    p1.font.name = FONT_MAIN
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_PRIMARY

    p1_sub = tf1.add_paragraph()
    p1_sub.text = "Adapting Whisper-Small with LoRA for Spoken Yoruba Scripture (BibleTTS)"
    p1_sub.font.name = FONT_MAIN
    p1_sub.font.size = Pt(20)
    p1_sub.font.color.rgb = ACCENT_CYAN
    p1_sub.space_before = Pt(10)

    p1_auth = tf1.add_paragraph()
    p1_auth.text = "Group Members: Pavio Muniz  •  Final Project Video Showcase (10–15 min)"
    p1_auth.font.name = FONT_MAIN
    p1_auth.font.size = Pt(14)
    p1_auth.font.bold = True
    p1_auth.font.color.rgb = TEXT_MUTED
    p1_auth.space_before = Pt(14)

    add_card(s1, Inches(0.9), Inches(3.75), Inches(5.5), Inches(2.9),
             "Project Goal",
             [
                 "Adapt openai/whisper-small (244M) to tonal Yoruba scripture.",
                 "Use PEFT LoRA (1.44% trainable params) on a single 16 GB GPU.",
                 "Preserve tonal diacritics & underdots (ẹ, ọ, ṣ)."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN)

    add_card(s1, Inches(6.9), Inches(3.75), Inches(5.5), Inches(2.9),
             "Headline Impact",
             [
                 "WER: 113.45% -> 48.51% (-64.94 pts).",
                 "CER: 81.63% -> 17.44% (-64.19 pts).",
                 "T-NEER Entity F1: 0.00% -> 83.15% (100% Precision)."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN)

    set_speaker_notes(s1,
        "Hello everyone! My name is Pavio Muniz, and today I'm presenting our final project: "
        "Neural Oral Bible Translation—adapting OpenAI's Whisper-Small with LoRA for spoken Yoruba scripture."
    )

    # =========================================================================
    # SLIDE 2: Problem Statement & Motivation
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "Problem Statement & Motivation", "Why Low-Resource Tonal Scripture ASR Matters", 2)

    add_card(s2, Inches(0.8), Inches(1.85), Inches(5.65), Inches(4.85),
             "The Real-World Need",
             [
                 "Over 1 billion people belong to oral-first language communities.",
                 "Oral Bible Translation (OBT) records spoken drafts directly—manual verification is slow.",
                 "Yoruba relies on 3 lexical tones and sub-dot characters (ẹ, ọ, ṣ).",
                 "Dropping or misplacing diacritics alters word and theological meaning."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="Domain: Oral-First Scripture Verification")

    add_card(s2, Inches(6.85), Inches(1.85), Inches(5.65), Inches(4.85),
             "Why Zero-Shot Whisper Fails",
             [
                 "Under-resourced African languages are scarce in Whisper's web-scale pretraining.",
                 "Zero-shot Whisper-Small suffers acoustic collapse ('dddd...' loops).",
                 "Baseline WER is 113.45% and recovers 0 / 104 theological entities (0.00% F1)."
             ],
             border_color=ACCENT_ROSE, header_color=ACCENT_ROSE,
             formula="Baseline: Unusable for Downstream Review")

    set_speaker_notes(s2,
        "Over a billion people rely on oral-first communication. In Oral Bible Translation, teams record spoken drafts, "
        "but reviewing them manually is a huge bottleneck. Unfortunately, standard multilingual ASR like Whisper-Small fails "
        "catastrophically on tonal Yoruba—producing 113.45% WER and 0% recall on key theological terms."
    )

    # =========================================================================
    # SLIDE 3: Project Walkthrough (1/7) — Core Code: Config & LoRA
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Project Walkthrough • Architecture & Code", "Modular Pipeline: ProjectConfig & LoRA Injection", 3)

    code_config = """@dataclass
class ProjectConfig:
    seed: int = 42
    model_name: str = "openai/whisper-small"
    language: str = "yo"
    task: str = "transcribe"
    target_sampling_rate: int = 16000

    # LoRA (1.44% trainable params)
    lora_r: int = 32
    lora_alpha: int = 64
    lora_dropout: float = 0.05
    lora_target_modules: Tuple[str, ...] = ("q_proj", "v_proj")

    # SpecAugment & Optimization
    freq_mask_param: int = 27
    time_mask_param: int = 100
    learning_rate: float = 1e-4
    num_train_epochs: int = 6
    fp16: bool = True"""

    code_model = """def build_whisper_lora_model(config: ProjectConfig, use_lora: bool = True):
    model = WhisperForConditionalGeneration.from_pretrained(config.model_name)
    model.generation_config.language = config.language
    model.generation_config.task = config.task
    model.generation_config.forced_decoder_ids = None
    model.config.use_cache = False

    if use_lora:
        lora_config = LoraConfig(
            r=config.lora_r,
            lora_alpha=config.lora_alpha,
            target_modules=list(config.lora_target_modules),
            lora_dropout=config.lora_dropout,
            bias="none",
        )
        model = get_peft_model(model, lora_config)
    return model"""

    add_code_card(s3, Inches(0.8), Inches(1.85), Inches(5.65), Inches(4.85),
                  "src/config.py — Hyperparameters", code_config,
                  border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO)

    add_code_card(s3, Inches(6.85), Inches(1.85), Inches(5.65), Inches(4.85),
                  "src/model.py — PEFT LoRA Wrapper", code_model,
                  border_color=ACCENT_CYAN, header_color=ACCENT_CYAN)

    set_speaker_notes(s3,
        "Walking through our codebase: src/config.py centralizes all hyperparameters, including LoRA rank 32, alpha 64, "
        "and SpecAugment masking. In src/model.py, we freeze Whisper-Small and inject LoRA adapters into q_proj and v_proj attention layers."
    )

    # =========================================================================
    # SLIDE 4: Project Walkthrough (2/7) — Training Pipeline
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "Project Walkthrough • Training Code", "Seq2SeqTrainer Pipeline & Best-Adapter Export (src/train.py)", 4)

    code_train = """training_args = Seq2SeqTrainingArguments(
    output_dir=output_dir,
    per_device_train_batch_size=8,
    gradient_accumulation_steps=4,
    learning_rate=1e-4,
    warmup_steps=500,
    num_train_epochs=6,
    lr_scheduler_type="cosine",
    fp16=use_fp16,
    eval_strategy="epoch",
    save_strategy="epoch",
    predict_with_generate=True,
    load_best_model_at_end=True,
    metric_for_best_model="wer",
    greater_is_better=False,
)

trainer.train()
trainer.data_collator = eval_collator  # Disable SpecAugment for test
test_metrics = trainer.evaluate(eval_dataset=test_dataset, metric_key_prefix="test")
model.save_pretrained(os.path.join(output_dir, "best_adapter"))"""

    add_code_card(s4, Inches(0.8), Inches(1.85), Inches(8.0), Inches(4.85),
                  "src/train.py — Training & Evaluation", code_train,
                  border_color=ACCENT_GREEN, header_color=ACCENT_GREEN)

    add_card(s4, Inches(9.05), Inches(1.85), Inches(3.45), Inches(4.85),
             "Key Design Points",
             [
                 "Cosine LR decay + 500 warmup steps.",
                 "Generative WER check every epoch.",
                 "Separate train vs. eval collators.",
                 "Exports compact 13.5 MB LoRA adapter."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=12)

    set_speaker_notes(s4,
        "In src/train.py, we use Hugging Face's Seq2SeqTrainer with cosine learning rate scheduling and generative WER evaluation each epoch. "
        "At the end of training, we disable SpecAugment on the collator for clean test evaluation and save the best adapter."
    )

    # =========================================================================
    # SLIDE 5: Project Walkthrough (3/7) — Colab Training Notebook
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Project Walkthrough • Notebook", "Colab Training Execution: 01_whisper_lora_training.ipynb", 5)

    add_fitted_image(s5, "presentation/training notebook.png",
                     Inches(0.8), Inches(1.85), Inches(8.1), Inches(4.9), border_color=ACCENT_CYAN)

    add_card(s5, Inches(9.15), Inches(1.85), Inches(3.35), Inches(4.9),
             "Notebook Steps",
             [
                 "Runs on Google Colab GPU.",
                 "Verifies CUDA & clones repo.",
                 "Executes 3-way ablation: Config A, B, and C.",
                 "Logs WER, CER & audio playback."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO, font_size=12)

    set_speaker_notes(s5,
        "Here is our training notebook running on Google Colab. It verifies the GPU, clones our repository, "
        "and runs all three experimental configurations: Zero-Shot, LoRA Raw, and LoRA with SpecAugment."
    )

    # =========================================================================
    # SLIDE 6: Project Walkthrough (4/7) — Saved Checkpoints & Phase 4 Outputs
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Project Walkthrough • Artifacts", "Saved LoRA Checkpoints & Phase 4 Evaluation Outputs", 6)

    lbl_a = s6.shapes.add_textbox(Inches(0.8), Inches(1.65), Inches(5.7), Inches(0.32))
    p_a = lbl_a.text_frame.paragraphs[0]
    p_a.text = "Saved Parameters (best_adapter — 13.5 MB)"
    p_a.font.name = FONT_MAIN
    p_a.font.size = Pt(13)
    p_a.font.bold = True
    p_a.font.color.rgb = ACCENT_CYAN

    add_fitted_image(s6, "presentation/saved parameters.png",
                     Inches(0.8), Inches(2.0), Inches(5.7), Inches(2.6), border_color=ACCENT_CYAN)

    lbl_b = s6.shapes.add_textbox(Inches(6.8), Inches(1.65), Inches(5.7), Inches(0.32))
    p_b = lbl_b.text_frame.paragraphs[0]
    p_b.text = "Phase 4 Outputs (Report & Results JSON)"
    p_b.font.name = FONT_MAIN
    p_b.font.size = Pt(13)
    p_b.font.bold = True
    p_b.font.color.rgb = ACCENT_GREEN

    add_fitted_image(s6, "presentation/phase4 outputs.png",
                     Inches(6.8), Inches(2.0), Inches(5.7), Inches(2.6), border_color=ACCENT_GREEN)

    add_card(s6, Inches(0.8), Inches(4.85), Inches(11.7), Inches(1.95),
             "Persisted Artifacts in Google Drive",
             [
                 "adapter_model.safetensors (13.5 MB) + adapter_config.json (1 KB) for both best_adapter and lora_raw.",
                 "phase4_report.md (6 KB) & phase4_results.json (109 KB): Full quantitative metrics, T-NEER audit & 151 verse predictions."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO, font_size=12)

    set_speaker_notes(s6,
        "All trained adapters and evaluation outputs are persisted to Google Drive. Each LoRA checkpoint is just 13.5 MB, "
        "and Phase 4 generates phase4_report.md and phase4_results.json powering our interactive web showcase."
    )

    # =========================================================================
    # SLIDE 7: Project Walkthrough (5/7) — Showcase Tab 1: Architecture & SpecAugment
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Project Walkthrough • Showcase UI", "Interactive Dashboard: Architecture & SpecAugment", 7)

    add_fitted_image(s7, "presentation/showcase_1_arch.jpg",
                     Inches(0.8), Inches(1.75), Inches(7.3), Inches(5.15), border_color=ACCENT_CYAN)

    add_card(s7, Inches(8.35), Inches(1.75), Inches(4.15), Inches(5.15),
             "Pipeline & Leakage Guard",
             [
                 "1.44% trainable params (3.54M / 245.27M).",
                 "48 kHz audio -> 16 kHz 80-ch log-mel.",
                 "SpecAugment: F=27 freq, T=100 time masks.",
                 "Canonical splits: 2,927 Train / 209 Val / 151 Test."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO, font_size=12)

    set_speaker_notes(s7,
        "This is our interactive project dashboard. At the top you see the headline metrics: 1.44% trainable parameters dropping WER from 113.45% to 48.51%. "
        "Below, we visualize the 48 kHz to 16 kHz pipeline, SpecAugment masking (F=27, T=100), and our canonical book-level split "
        "with 2,927 train, 209 validation, and 151 held-out test clips."
    )

    # =========================================================================
    # SLIDE 8: Project Walkthrough (6/7) — Showcase Tab 2: Ablation & Diacritic Gap
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Project Walkthrough • Results", "3-Way Ablation & Diacritic Gap Analysis", 8)

    add_fitted_image(s8, "presentation/showcase_2_ablation.jpg",
                     Inches(0.8), Inches(1.75), Inches(7.3), Inches(5.15), border_color=ACCENT_CYAN)

    add_card(s8, Inches(8.35), Inches(1.75), Inches(4.15), Inches(5.15),
             "Quantitative Findings",
             [
                 "Config A (Zero-Shot): 113.45% WER, 81.63% CER.",
                 "Config B (LoRA Raw): Best WER at 48.51% (-64.94 pts).",
                 "Config C (SpecAug): Best CER at 17.44% (-64.19 pts).",
                 "Diacritic Gap: +9.02 pts WER from tonal marks & underdots."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN, font_size=12)

    set_speaker_notes(s8,
        "In our 3-way ablation, LoRA Raw achieves the best WER at 48.51%, while LoRA + SpecAugment achieves the best CER at 17.44%. "
        "Stripping tonal marks and underdots drops Config B's WER to 39.49%—revealing a +9.02 point diacritic gap."
    )

    # =========================================================================
    # SLIDE 9: Project Walkthrough (7/7) — Showcase Tabs 3 & 4: T-NEER & Verse Diffs
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Project Walkthrough • Evaluation", "T-NEER Theological Entity Audit & Yoruba Verse Diffs", 9)

    add_fitted_image(s9, "presentation/showcase_3_tneer.jpg",
                     Inches(0.8), Inches(1.75), Inches(5.75), Inches(3.85), border_color=ACCENT_INDIGO)

    add_fitted_image(s9, "presentation/showcase_4_verses.jpg",
                     Inches(6.78), Inches(1.75), Inches(5.75), Inches(3.85), border_color=ACCENT_GREEN)

    add_card(s9, Inches(0.8), Inches(5.75), Inches(11.73), Inches(1.2),
             "Semantic & Qualitative Impact",
             [
                 "T-NEER (104 occurrences / 24 terms): 0.00% -> 83.15% F1 (100% Precision). Verse Diffs: Eliminates 'daaaa...' collapse."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=12)

    set_speaker_notes(s9,
        "On the left, our T-NEER audit tracks 104 occurrences of 24 curated Yoruba theological terms: zero-shot scores 0%, "
        "while LoRA Raw jumps to 83.15% F1 with 100% precision. On the right, the Verse Diff Explorer shows how LoRA eliminates "
        "zero-shot character repetition loops and produces fluent Yoruba."
    )

    # =========================================================================
    # SLIDE 10: Live Demo — Gradio Inference (Zero-Shot vs. LoRA Raw)
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Project Walkthrough • Live Demo", "Live Gradio App (app.py): Zero-Shot vs. LoRA Raw", 10)

    lbl_zs = s10.shapes.add_textbox(Inches(0.8), Inches(1.65), Inches(5.7), Inches(0.32))
    p_zs = lbl_zs.text_frame.paragraphs[0]
    p_zs.text = "Config A: Zero-Shot Baseline (Acoustic Collapse)"
    p_zs.font.name = FONT_MAIN
    p_zs.font.size = Pt(13)
    p_zs.font.bold = True
    p_zs.font.color.rgb = ACCENT_ROSE

    add_fitted_image(s10, "presentation/gradio_zeroshot.png",
                     Inches(0.8), Inches(2.0), Inches(5.7), Inches(3.2), border_color=ACCENT_ROSE)

    lbl_lr = s10.shapes.add_textbox(Inches(6.8), Inches(1.65), Inches(5.7), Inches(0.32))
    p_lr = lbl_lr.text_frame.paragraphs[0]
    p_lr.text = "Config B: LoRA Raw r=32 (Detects Mímọ́)"
    p_lr.font.name = FONT_MAIN
    p_lr.font.size = Pt(13)
    p_lr.font.bold = True
    p_lr.font.color.rgb = ACCENT_GREEN

    add_fitted_image(s10, "presentation/gradio_lora_raw.jpg",
                     Inches(6.8), Inches(2.0), Inches(5.7), Inches(3.2), border_color=ACCENT_GREEN)

    add_card(s10, Inches(0.8), Inches(5.42), Inches(11.7), Inches(1.48),
             "Live Inference on 24s Spoken Yoruba Clip (1PE_001_Verse_002.wav)",
             [
                 "Zero-Shot outputs 'ọọọọọ...' with 0 entities; LoRA Raw transcribes fluent Yoruba and flags 'Mímọ́' in T-NEER."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=12)

    set_speaker_notes(s10,
        "Here is our live Gradio app running on the exact same 24-second Yoruba clip. Zero-shot collapses into a repetition loop "
        "and detects nothing, while our 13.5 MB LoRA Raw adapter produces fluent Yoruba and detects the theological entity 'Mímọ́'."
    )

    # =========================================================================
    # SLIDE 11: Challenges & Limitations
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "Challenges & Limitations", "Technical & Linguistic Hurdles Encountered", 11)

    add_card(s11, Inches(0.8), Inches(1.85), Inches(5.65), Inches(4.85),
             "Linguistic & Data Challenges",
             [
                 "Tonal Diacritic Bottleneck: +9.02 pts of remaining WER comes from tone marks & underdots.",
                 "Zero-Shot Collapse: Vanilla Whisper loops indefinitely on unseen Yoruba phonetics.",
                 "Book-Level Leakage Risk: Random verse splits inflate accuracy by memorizing speaker cadence.",
                 "Partial HF Mirror: Required canonical fallback splits when JHN/ROM were absent."
             ],
             border_color=ACCENT_ROSE, header_color=ACCENT_ROSE)

    add_card(s11, Inches(6.85), Inches(1.85), Inches(5.65), Inches(4.85),
             "Engineering & Compute Hurdles",
             [
                 "16 GB VRAM Constraint: Full fine-tuning of 244M params risks OOM on Colab T4.",
                 "Colab Package Conflicts: torchao incompatibility required explicit uninstallation.",
                 "Local Gradio Inference: CPU-only macOS execution has higher latency than CUDA."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO)

    set_speaker_notes(s11,
        "We faced several real hurdles: tonal diacritics account for over 9 points of WER, random verse splits risk speaker leakage, "
        "and Colab's 16 GB VRAM plus torchao dependency conflicts required careful engineering."
    )

    # =========================================================================
    # SLIDE 12: Solutions Implemented
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "Solutions Implemented", "Architectural Choices, Debugging & Workarounds", 12)

    add_card(s12, Inches(0.8), Inches(1.85), Inches(5.65), Inches(4.85),
             "Modeling & Regularization",
             [
                 "PEFT LoRA (r=32, alpha=64): Cut trainable params to 1.44% with fp16 & grad accumulation.",
                 "SpecAugment (F=27, T=100): Regularized spectrogram training, achieving best CER (17.44%).",
                 "Separate Collators: Applied SpecAugment in training only, disabled for clean evaluation."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN)

    add_card(s12, Inches(6.85), Inches(1.85), Inches(5.65), Inches(4.85),
             "Data & Evaluation Rigor",
             [
                 "Canonical USFM Book Splits: Zero verse/speaker leakage across Train, Val, and Test.",
                 "Unicode NFC Normalization: Standardized Yoruba combining diacritics before scoring.",
                 "Custom T-NEER Audit: Automated precision/recall/F1 tracking across 24 theological terms."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN)

    set_speaker_notes(s12,
        "To solve these, we used LoRA at 1.44% trainable parameters, enforced strict book-level splits with Unicode NFC normalization, "
        "separated train/eval collators, and built the custom T-NEER entity audit."
    )

    # =========================================================================
    # SLIDE 13: Future Enhancements
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_header(s13, "Future Enhancements", "Roadmap for Scalability, Accuracy & Deployment", 13)

    add_card(s13, Inches(0.8), Inches(1.85), Inches(3.7), Inches(4.85),
             "Close the Diacritic Gap",
             [
                 "Add a Yoruba tonal/diacritic restoration post-processor.",
                 "Explore character-aware or phoneme-aligned decoding."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN)

    add_card(s13, Inches(4.8), Inches(1.85), Inches(3.7), Inches(4.85),
             "Scale Models & Languages",
             [
                 "Benchmark Whisper-Large-v3 & SeamlessM4T.",
                 "Expand to other BibleTTS languages (Ewe, Twi, Hausa)."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO)

    add_card(s13, Inches(8.8), Inches(1.85), Inches(3.7), Inches(4.85),
             "Production Deployment",
             [
                 "Host Gradio app on Hugging Face Spaces with GPU.",
                 "Enable streaming chunked audio for real-time OBT review."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN)

    set_speaker_notes(s13,
        "Next steps include adding a Yoruba diacritic restoration post-processor to close the 9-point gap, "
        "scaling to Whisper-Large-v3 and other BibleTTS languages, and deploying the Gradio app to Hugging Face Spaces."
    )

    # =========================================================================
    # SLIDE 14: References
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14)
    add_header(s14, "References", "Literature, Datasets & Open-Source Libraries", 14)

    add_card(s14, Inches(0.8), Inches(1.85), Inches(5.65), Inches(4.85),
             "Literature & Datasets",
             [
                 "Radford et al. (2022) — Robust Speech Recognition via Large-Scale Weak Supervision (Whisper).",
                 "Hu et al. (2021) — LoRA: Low-Rank Adaptation of Large Language Models.",
                 "Park et al. (2019) — SpecAugment: Simple Data Augmentation for ASR.",
                 "BibleTTS / OpenSLR-129 — Yoruba & Sub-Saharan Scripture Speech Corpus."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO, font_size=12)

    add_card(s14, Inches(6.85), Inches(1.85), Inches(5.65), Inches(4.85),
             "Libraries, Frameworks & Tools",
             [
                 "PyTorch & torchaudio — Tensor computation & spectrogram masking.",
                 "Hugging Face Transformers, PEFT & Datasets — Seq2SeqTrainer & LoRA.",
                 "Gradio & librosa — Interactive live inference UI & 16 kHz resampling.",
                 "jiwer & python-pptx — WER/CER scoring & automated deck generation."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=12)

    set_speaker_notes(s14,
        "Our work builds on Whisper, LoRA, SpecAugment, and the BibleTTS OpenSLR-129 dataset, "
        "implemented with PyTorch, Hugging Face Transformers, PEFT, Gradio, and jiwer."
    )

    # =========================================================================
    # SLIDE 15: Course Reflection
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    set_slide_background(s15)
    add_header(s15, "Course Reflection", "Lessons Learned & Future Coding Interests", 15)

    add_card(s15, Inches(0.8), Inches(1.85), Inches(5.65), Inches(4.85),
             "What This Course Taught Me",
             [
                 "Bridging Theory & Practice: Turning multimodal alignment theory into a working 1.44% LoRA pipeline.",
                 "Evaluation Matters: Aggregate WER hid the +9.02 diacritic gap and 0% entity recall until we built T-NEER.",
                 "Reproducibility: Modular code, fixed seeds, and book-level splits are essential for trustworthy ML."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN)

    add_card(s15, Inches(6.85), Inches(1.85), Inches(5.65), Inches(4.85),
             "Future Interests in Coding & AI",
             [
                 "Low-Resource Speech & NLP: Building accessible AI tools for underrepresented languages.",
                 "Parameter-Efficient Adaptation: Deploying compact adapters for edge and community hardware.",
                 "End-to-End Multimodal Apps: Connecting PyTorch models to clean, interactive user interfaces."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="Thank You!  •  Questions Welcome")

    set_speaker_notes(s15,
        "Reflecting on this course, the biggest lesson was that rigorous, domain-specific evaluation like T-NEER matters just as much as model training. "
        "Going forward, I'm excited to keep building parameter-efficient speech and multimodal AI systems for underrepresented languages. Thank you!"
    )

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"Successfully generated v5 PowerPoint presentation at: {output_path}")


if __name__ == "__main__":
    build_presentation()
