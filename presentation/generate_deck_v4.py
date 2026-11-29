#!/usr/bin/env python3
"""
Generates v4 of the Project Presentation (.pptx) — 100% focused on the Final Project:
Neural Oral Bible Translation (Whisper-Small + LoRA on BibleTTS Yoruba),
including core code, training notebook screenshot, saved LoRA checkpoints,
Phase 4 outputs & evaluation results, and the Showcase + Gradio interfaces.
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


def build_presentation(output_path="presentation/MultiModal_Audio_Alignment_v4.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette: Modern Obsidian Dark Mode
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

    TOTAL_SLIDES = 14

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
        p_tag.font.size = Pt(11)
        p_tag.font.bold = True
        p_tag.font.color.rgb = ACCENT_CYAN

        num_box = slide.shapes.add_textbox(Inches(10.5), Inches(0.42), Inches(2.0), Inches(0.32))
        tf_num = num_box.text_frame
        p_num = tf_num.paragraphs[0]
        p_num.text = f"SLIDE {slide_num} / {TOTAL_SLIDES}"
        p_num.alignment = PP_ALIGN.RIGHT
        p_num.font.size = Pt(11)
        p_num.font.bold = True
        p_num.font.color.rgb = TEXT_MUTED

        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.733), Inches(0.8))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_PRIMARY

    def add_card(slide, left, top, width, height, title, content_bullets,
                 border_color=CARD_BORDER, header_color=ACCENT_INDIGO, formula=None, font_size=12):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = CARD_BG
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.22)
        tf.margin_right = Inches(0.22)
        tf.margin_top = Inches(0.20)
        tf.margin_bottom = Inches(0.18)

        p_head = tf.paragraphs[0]
        p_head.text = title
        p_head.font.size = Pt(15)
        p_head.font.bold = True
        p_head.font.color.rgb = header_color
        p_head.space_after = Pt(6)

        if formula:
            p_form = tf.add_paragraph()
            p_form.text = formula
            p_form.font.size = Pt(11)
            p_form.font.bold = True
            p_form.font.color.rgb = ACCENT_CYAN
            p_form.space_after = Pt(8)

        for bullet in content_bullets:
            p = tf.add_paragraph()
            p.text = f"•  {bullet}"
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_PRIMARY
            p.space_after = Pt(5)

    def add_code_card(slide, left, top, width, height, title, code_text,
                      border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=10):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = CODE_BG
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.20)
        tf.margin_right = Inches(0.20)
        tf.margin_top = Inches(0.16)
        tf.margin_bottom = Inches(0.16)

        p_head = tf.paragraphs[0]
        p_head.text = title
        p_head.font.size = Pt(13)
        p_head.font.bold = True
        p_head.font.color.rgb = header_color
        p_head.space_after = Pt(6)

        for line in code_text.strip("\n").split("\n"):
            p = tf.add_paragraph()
            p.text = line
            p.font.name = "Menlo"
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_PRIMARY
            p.space_after = Pt(1.5)

    def set_speaker_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # =========================================================================
    # SLIDE 1: Title Slide — 100% Final Project
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    title_box = s1.shapes.add_textbox(Inches(0.9), Inches(0.85), Inches(11.5), Inches(2.1))
    tf1 = title_box.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "Neural Oral Bible Translation"
    p1.font.size = Pt(38)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_PRIMARY

    p1_sub = tf1.add_paragraph()
    p1_sub.text = "Whisper-Small + LoRA on BibleTTS Yoruba: End-to-End Implementation, Phase 4 Evaluation & Interactive Showcase"
    p1_sub.font.size = Pt(19)
    p1_sub.font.color.rgb = ACCENT_CYAN
    p1_sub.space_before = Pt(8)

    p1_meta = tf1.add_paragraph()
    p1_meta.text = "Final Project Presentation  •  100% Project Implementation, Checkpoints, Phase 4 Outputs & Live Interfaces"
    p1_meta.font.size = Pt(12)
    p1_meta.font.color.rgb = TEXT_MUTED
    p1_meta.space_before = Pt(8)

    add_card(s1, Inches(0.9), Inches(3.25), Inches(5.5), Inches(3.45),
             "Core Achievement",
             [
                 "Adapted openai/whisper-small (244M params) using LoRA (1.44% trainable).",
                 "WER dropped from 113.45% (Zero-Shot) to 48.51% (-64.94 pts).",
                 "CER dropped from 81.63% to 17.44% (-64.19 pts).",
                 "Theological Named Entity F1 jumped from 0.00% to 83.15% (100% Precision)."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="13.5 MB LoRA Adapter  •  Single Tesla T4 (16 GB)")

    add_card(s1, Inches(6.9), Inches(3.25), Inches(5.5), Inches(3.45),
             "Deliverables Covered Today",
             [
                 "Modular Python Pipeline: config.py, dataset.py, model.py, train.py, phase4_eval.py.",
                 "Colab Training Notebook & Google Drive LoRA Checkpoints (best_adapter, lora_raw).",
                 "Phase 4 Outputs: phase4_report.md & phase4_results.json.",
                 "Interactive Results Dashboard (showcase/) & Live Gradio App (app.py)."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Repository: github.com/paviomuniz/deepwork")

    set_speaker_notes(s1,
        "Welcome to the final project presentation for Neural Oral Bible Translation. "
        "This deck covers 100% of our implemented system: architecture, core code, Colab training notebook, "
        "saved LoRA checkpoints, Phase 4 evaluation outputs, and our interactive Showcase and Gradio interfaces."
    )

    # =========================================================================
    # SLIDE 2: Problem & Motivation
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "Problem & Motivation", "Why Standard Whisper Fails on Spoken Yoruba Scripture", 2)

    add_card(s2, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.05),
             "Zero-Shot Failure on Low-Resource Tonal Audio",
             [
                 "Yoruba is a tonal language with 3 tones (high, mid, low) and sub-dot characters (ẹ, ọ, ṣ).",
                 "Stripping diacritics or misreading pitch alters lexical and theological meaning.",
                 "Zero-shot Whisper-Small suffers catastrophic acoustic collapse: outputting 'dddd...' loops or phonetic gibberish.",
                 "Zero-shot recovers 0 / 104 curated theological entities (0.00% F1)."
             ],
             border_color=ACCENT_ROSE, header_color=ACCENT_ROSE,
             formula="Baseline: 113.45% WER  |  0 / 104 Entities")

    add_card(s2, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.05),
             "Our Parameter-Efficient Solution (LoRA)",
             [
                 "Freeze base Whisper-Small weights to preserve multilingual acoustic-linguistic priors.",
                 "Inject low-rank adapters (r=32, alpha=64) into attention q_proj and v_proj layers.",
                 "Train only 1.44% of parameters (~3.54M / 245.27M) in fp16 on a single 16 GB Tesla T4.",
                 "Evaluate both raw log-mel features and SpecAugment regularization."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="W = W_0 + (64/32) * B * A  (1.44% Trainable)")

    set_speaker_notes(s2,
        "Yoruba relies heavily on tonal diacritics and underdots. Zero-shot Whisper-Small collapses into repetition loops "
        "and misses 100% of theological entities. Using LoRA with r=32 and alpha=64 adapts the model with just 1.44% trainable parameters."
    )

    # =========================================================================
    # SLIDE 3: System Architecture & Dataset Pipeline
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "System Architecture", "BibleTTS Yoruba Pipeline & 3-Way Ablation Design", 3)

    add_card(s3, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.05),
             "Data & Preprocessing (src/dataset.py)",
             [
                 "Source: Imakandi-Labs/bibletss-yoruba (48 kHz -> resampled to 16 kHz).",
                 "Duration Filtering: Clips between 1.0s and 30.0s.",
                 "Feature Extraction: 80-channel Log-Mel Spectrograms + Unicode NFC Yoruba text.",
                 "Strict Book-Level Splits (Zero Leakage):",
                 "  • Train: Remaining New Testament books",
                 "  • Validation: ROM & 1CO  |  Held-Out Test: JHN (+ COL, GAL, EPH)"
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="16 kHz Audio -> 80-ch Log-Mel -> Whisper Encoder")

    add_card(s3, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.05),
             "3-Way Ablation & Evaluation Metrics",
             [
                 "Config A (Zero-Shot Baseline): Vanilla openai/whisper-small.",
                 "Config B (LoRA Raw): LoRA (r=32, alpha=64) on raw log-mel features.",
                 "Config C (LoRA + SpecAugment): LoRA + frequency (F=27) & time (T=100) masking.",
                 "Evaluation Suite (src/evaluate.py & src/phase4_eval.py):",
                 "  • Diacritic-Preserving & Diacritic-Stripped WER / CER",
                 "  • T-NEER: Precision, Recall & F1 on 24 curated theological terms"
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="3 Configs x (WER + CER + No-Tone + T-NEER)")

    set_speaker_notes(s3,
        "We enforced strict book-level splits so no verse leaks between training, validation, and test sets. "
        "We compare three configurations across standard WER/CER, diacritic-stripped WER/CER, and our custom Theological Named Entity Error Audit (T-NEER)."
    )

    # =========================================================================
    # SLIDE 4: Core Code (1/2) — Config & LoRA Model
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "Core Code (1/2)", "ProjectConfig, LoRA Injection & SpecAugment (src/config.py, src/model.py)", 4)

    code_config = """@dataclass
class ProjectConfig:
    seed: int = 42
    model_name: str = "openai/whisper-small"
    language: str = "yo"
    task: str = "transcribe"
    target_sampling_rate: int = 16000

    # LoRA Configuration
    lora_r: int = 32
    lora_alpha: int = 64
    lora_dropout: float = 0.05
    lora_target_modules: Tuple[str, ...] = ("q_proj", "v_proj")

    # SpecAugment & Optimization
    freq_mask_param: int = 27
    time_mask_param: int = 100
    learning_rate: float = 1e-4
    warmup_steps: int = 500
    per_device_train_batch_size: int = 8
    gradient_accumulation_steps: int = 4
    num_train_epochs: int = 6
    fp16: bool = True"""

    code_model = """def apply_spec_augment(input_features, freq_mask_param=27, time_mask_param=100):
    freq_mask = T.FrequencyMasking(freq_mask_param=freq_mask_param)
    time_mask = T.TimeMasking(time_mask_param=time_mask_param)
    return time_mask(freq_mask(input_features))

def build_whisper_lora_model(config: ProjectConfig, use_lora: bool = True):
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

    add_code_card(s4, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.1),
                  "src/config.py — ProjectConfig", code_config,
                  border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO, font_size=9.5)

    add_code_card(s4, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.1),
                  "src/model.py — LoRA & SpecAugment", code_model,
                  border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=9.5)

    set_speaker_notes(s4,
        "ProjectConfig defines all hyperparameters in one dataclass. In src/model.py, apply_spec_augment masks "
        "frequency and time bands on log-mel spectrograms, and build_whisper_lora_model injects PEFT LoRA into q_proj and v_proj."
    )

    # =========================================================================
    # SLIDE 5: Core Code (2/2) — Seq2SeqTrainer & Adapter Saving
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Core Code (2/2)", "Training Loop, Eval Collator & Adapter Export (src/train.py)", 5)

    code_train = """training_args = Seq2SeqTrainingArguments(
    output_dir=output_dir,   # .../lora_raw or .../lora_specaug
    per_device_train_batch_size=config.per_device_train_batch_size,
    gradient_accumulation_steps=config.gradient_accumulation_steps,
    learning_rate=config.learning_rate,
    warmup_steps=config.warmup_steps,
    num_train_epochs=config.num_train_epochs,
    lr_scheduler_type="cosine",
    fp16=use_fp16,
    eval_strategy="epoch",
    save_strategy="epoch",
    predict_with_generate=True,
    generation_max_length=225,
    load_best_model_at_end=True,
    metric_for_best_model="wer",
    greater_is_better=False,
)

trainer = Seq2SeqTrainer(
    args=training_args, model=model,
    train_dataset=train_dataset, eval_dataset=eval_dataset,
    data_collator=train_collator,
    compute_metrics=make_compute_metrics(processor.tokenizer),
    processing_class=processor.feature_extractor,
)
trainer.train()

trainer.data_collator = eval_collator
test_metrics = trainer.evaluate(eval_dataset=test_dataset, metric_key_prefix="test")
adapter_dir = os.path.join(output_dir, "best_adapter")
model.save_pretrained(adapter_dir)
processor.save_pretrained(adapter_dir)"""

    add_code_card(s5, Inches(0.8), Inches(1.75), Inches(8.1), Inches(5.1),
                  "src/train.py — Seq2SeqTrainer & Checkpoint Export", code_train,
                  border_color=ACCENT_GREEN, header_color=ACCENT_GREEN, font_size=9.5)

    add_card(s5, Inches(9.15), Inches(1.75), Inches(3.35), Inches(5.1),
             "Training Highlights",
             [
                 "Cosine LR schedule with 500 warmup steps stabilizes LoRA convergence.",
                 "Generative validation every epoch using WER as best-model criterion.",
                 "SpecAugment disabled automatically during test evaluation.",
                 "Exports compact best_adapter + processor bundle to Google Drive."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Effective Batch Size = 8 x 4 = 32", font_size=11)

    set_speaker_notes(s5,
        "In src/train.py, Seq2SeqTrainer runs 6 epochs with cosine learning rate decay, generative WER evaluation per epoch, "
        "and saves the best LoRA adapter and processor to best_adapter."
    )

    # =========================================================================
    # SLIDE 6: Training Notebook Execution
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Training Notebook", "Colab Execution: notebooks/01_whisper_lora_training.ipynb", 6)

    add_fitted_image(s6, "presentation/training notebook.png",
                     Inches(0.8), Inches(1.75), Inches(8.2), Inches(5.1), border_color=ACCENT_CYAN)

    add_card(s6, Inches(9.25), Inches(1.75), Inches(3.25), Inches(5.1),
             "Notebook Execution Flow",
             [
                 "Runs on Google Colab Tesla T4 (16 GB VRAM).",
                 "Cell 1: Checks GPU (!nvidia-smi), clones deepwork repo, installs requirements.",
                 "Cell 3: Imports ProjectConfig, dataset loaders, evaluation metrics & LoRA builder.",
                 "Executes Config A, Config B (LoRA Raw), and Config C (LoRA + SpecAugment).",
                 "Includes side-by-side audio playback."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="01_whisper_lora_training.ipynb", font_size=11)

    set_speaker_notes(s6,
        "Our training notebook orchestrates environment setup, repository cloning, and all three experimental runs on a Google Colab Tesla T4 GPU."
    )

    # =========================================================================
    # SLIDE 7: Saved Parameters — best_adapter & lora_raw
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Saved Parameters", "Trained LoRA Checkpoints: best_adapter & lora_raw", 7)

    lbl_left = s7.shapes.add_textbox(Inches(0.8), Inches(1.65), Inches(5.7), Inches(0.32))
    p_l = lbl_left.text_frame.paragraphs[0]
    p_l.text = "Saved Parameters (deepwork_checkpoints > best_adapter)"
    p_l.font.size = Pt(13)
    p_l.font.bold = True
    p_l.font.color.rgb = ACCENT_CYAN

    add_fitted_image(s7, "presentation/saved parameters.png",
                     Inches(0.8), Inches(2.02), Inches(5.7), Inches(2.8), border_color=ACCENT_CYAN)

    lbl_right = s7.shapes.add_textbox(Inches(6.8), Inches(1.65), Inches(5.7), Inches(0.32))
    p_r = lbl_right.text_frame.paragraphs[0]
    p_r.text = "Parameters LoRA Raw (deepwork_checkpoints > lora_raw)"
    p_r.font.size = Pt(13)
    p_r.font.bold = True
    p_r.font.color.rgb = ACCENT_GREEN

    add_fitted_image(s7, "presentation/Parameters LoRA raw.png",
                     Inches(6.8), Inches(2.02), Inches(5.7), Inches(2.8), border_color=ACCENT_GREEN)

    add_card(s7, Inches(0.8), Inches(5.05), Inches(11.7), Inches(1.85),
             "Checkpoint Artifact Breakdown (Google Drive Persistence)",
             [
                 "adapter_model.safetensors (13.5 MB): Trained LoRA weights (vs. ~967 MB full Whisper-Small fp32 weights).",
                 "adapter_config.json (1 KB): Stores r=32, lora_alpha=64, target_modules=['q_proj', 'v_proj'], lora_dropout=0.05.",
                 "tokenizer.json (3.7 MB), tokenizer_config.json (2 KB), processor_config.json (409 B): Complete Yoruba inference bundle."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO, font_size=11)

    set_speaker_notes(s7,
        "Both best_adapter and lora_raw are persisted in Google Drive. Each adapter is only 13.5 MB in safetensors format, "
        "alongside adapter_config.json and the tokenizer/processor files."
    )

    # =========================================================================
    # SLIDE 8: Phase 4 Outputs (Screenshot + Pipeline)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Phase 4 Outputs", "Phase 4 Evaluation Artifacts: phase4_report.md & phase4_results.json", 8)

    add_fitted_image(s8, "presentation/phase4 outputs.png",
                     Inches(0.8), Inches(1.75), Inches(8.1), Inches(5.1), border_color=ACCENT_GREEN)

    add_card(s8, Inches(9.15), Inches(1.75), Inches(3.35), Inches(5.1),
             "Phase 4 Evaluation Scope",
             [
                 "Generated by notebooks/02_phase4_evaluation.ipynb & src/phase4_eval.py.",
                 "phase4_report.md (6 KB): Full markdown tables for Tasks 4.1, 4.2, and 4.3.",
                 "phase4_results.json (109 KB): Per-verse predictions, WER/CER, and T-NEER entity hits.",
                 "Powers the interactive Showcase dashboard (showcase/data.js)."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="deepwork_checkpoints > phase4_outputs", font_size=11)

    set_speaker_notes(s8,
        "Here is our Phase 4 output directory in Google Drive containing phase4_report.md (6 KB) and phase4_results.json (109 KB). "
        "These files store the complete held-out test metrics and per-verse transcripts used in our report and interactive web showcase."
    )

    # =========================================================================
    # SLIDE 9: Showcase Tab 1 — Architecture & SpecAugment
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Results Interface • Tab 1", "Interactive Showcase: Architecture & SpecAugment", 9)

    add_fitted_image(s9, "presentation/showcase_1_arch.jpg",
                     Inches(0.8), Inches(1.70), Inches(7.3), Inches(5.25), border_color=ACCENT_CYAN)

    add_card(s9, Inches(8.35), Inches(1.70), Inches(4.15), Inches(5.25),
             "Key Highlights",
             [
                 "1.44% trainable parameters (3.54M / 245.27M) drops WER from 113.45% to 48.51%.",
                 "48 kHz studio audio resampled to 16 kHz mono 80-ch log-mel spectrograms.",
                 "SpecAugment masks frequency (F=27) and time (T=100) bands.",
                 "Canonical book-level split: 2,927 Train / 209 Val / 151 Held-Out Test clips."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="Tab 1: End-to-End Pipeline & Leakage Guard", font_size=11)

    set_speaker_notes(s9,
        "This is our interactive project dashboard summarizing the full pipeline. At the top, you can see the headline impact: "
        "we adapted openai/whisper-small using LoRA with just 1.44% trainable parameters (3.54M out of 245.27M), dropping Word Error Rate "
        "from 113.45% down to 48.51%. Looking at the pipeline flow: we take 48 kHz BibleTTS Yoruba studio audio, resample it to 16 kHz mono, "
        "and extract 80-channel log-mel spectrograms. During training, we compare raw features against SpecAugment, which masks frequency bands "
        "(F=27) and time steps (T=100) to prevent overfitting. Crucially, on the bottom right, we enforced a canonical book-level split—"
        "2,927 training clips, 209 validation clips (1CO, EZR), and 151 held-out test clips (COL, GAL, EPH)—so the model never sees the same "
        "chapter or speaker cadence across splits."
    )

    # =========================================================================
    # SLIDE 10: Showcase Tab 2 — Ablation & Diacritic Gap
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Results Interface • Tab 2", "Interactive Showcase: 3-Way Ablation & Diacritic Gap", 10)

    add_fitted_image(s10, "presentation/showcase_2_ablation.jpg",
                     Inches(0.8), Inches(1.70), Inches(7.3), Inches(5.25), border_color=ACCENT_CYAN)

    add_card(s10, Inches(8.35), Inches(1.70), Inches(4.15), Inches(5.25),
             "Ablation & Diacritic Findings",
             [
                 "Config A (Zero-Shot): 113.45% WER, 81.63% CER.",
                 "Config B (LoRA Raw): Best WER at 48.51% (-64.94 pts).",
                 "Config C (LoRA + SpecAug): Best CER at 17.44% (-64.19 pts).",
                 "Diacritic Gap: Stripping tone/underdots drops Config B WER to 39.49% (+9.02 gap)."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="Tab 2: Tonal Accents Drive Remaining Error", font_size=11)

    set_speaker_notes(s10,
        "Moving to our 3-way ablation results: Config A is the zero-shot Whisper-Small baseline, which completely fails on spoken Yoruba "
        "with 113.45% WER and 81.63% CER. When we add LoRA without SpecAugment (Config B), WER drops by nearly 65 points to 48.51%. "
        "Adding SpecAugment (Config C) achieves our lowest Character Error Rate at 17.44%. What's especially revealing is the Diacritic Gap "
        "in the table below. When we strip tonal marks and underdots, Config B's WER drops from 48.51% to 39.49%—a +9.02 point gap. "
        "That tells us most of the remaining error isn't mishearing words, it's purely tonal accent and underdot placement."
    )

    # =========================================================================
    # SLIDE 11: Showcase Tab 3 — T-NEER Entity Audit
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "Results Interface • Tab 3", "Interactive Showcase: T-NEER Theological Entity Audit", 11)

    add_fitted_image(s11, "presentation/showcase_3_tneer.jpg",
                     Inches(0.8), Inches(1.70), Inches(7.3), Inches(5.25), border_color=ACCENT_INDIGO)

    add_card(s11, Inches(8.35), Inches(1.70), Inches(4.15), Inches(5.25),
             "T-NEER Audit Summary",
             [
                 "Evaluates 104 occurrences across 24 curated Yoruba theological terms.",
                 "Zero-Shot recovers 0 / 104 entities (0.00% F1).",
                 "Config B (LoRA Raw) achieves 100.00% Precision, 71.15% Recall, 83.15% F1 (74 / 104 TP).",
                 "Config C (SpecAug) achieves 81.36% F1 (72 / 104 TP)."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Tab 3: Semantic Reliability Restored", font_size=11)

    set_speaker_notes(s11,
        "Standard WER treats every word equally, but in scripture translation, missing a theological name or concept changes the meaning of a verse. "
        "So we built T-NEER—our Theological Named Entity Error Audit—tracking 104 occurrences across 24 curated Yoruba terms like Jesu, Olorun, "
        "Oluwa, and Emi Mimo. Zero-shot Whisper recovered 0 out of 104 entities—a 0.00% F1 score. With LoRA Raw (Config B), precision jumped to "
        "100.00% and F1 reached 83.15% (74 out of 104 entities recovered). That's a massive leap in semantic reliability."
    )

    # =========================================================================
    # SLIDE 12: Showcase Tab 4 — Yoruba Verse Diff Explorer
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "Results Interface • Tab 4", "Interactive Showcase: Yoruba Verse Diff Explorer", 12)

    add_fitted_image(s12, "presentation/showcase_4_verses.jpg",
                     Inches(0.8), Inches(1.70), Inches(7.3), Inches(5.25), border_color=ACCENT_GREEN)

    add_card(s12, Inches(8.35), Inches(1.70), Inches(4.15), Inches(5.25),
             "Qualitative Diff Highlights",
             [
                 "Browse all 151 held-out test verses with word-level color diffs.",
                 "Config A (Zero-Shot) collapses into 'daaaaa...' character loops.",
                 "LoRA Raw & SpecAugment produce fluent Yoruba matching ground truth.",
                 "Color legend: Green = exact, Amber = tone/diacritic, Red = mismatch."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="Tab 4: Hallucination Loops Eliminated", font_size=11)

    set_speaker_notes(s12,
        "Here is what that improvement looks like on an actual held-out test verse. On Test Verse #1, the zero-shot baseline suffers total "
        "acoustic collapse—it literally outputs a string of 'd' characters (daaaaaaaaa...) and nothing else. By contrast, LoRA Raw and LoRA + SpecAugment "
        "produce fluent, accurate Yoruba that closely tracks the ground truth. The color-coding highlights exact word matches in green, minor "
        "tone/diacritic mismatches in amber, and remaining word errors in red—making it easy to inspect how LoRA eliminates hallucination loops."
    )

    # =========================================================================
    # SLIDE 13: Showcase Tab 5 — Live Inference (Gradio) & Final Takeaways
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_header(s13, "Results Interface • Tab 5", "Live Inference (Gradio App) & Final Takeaways", 13)

    add_fitted_image(s13, "presentation/showcase_5_gradio.jpg",
                     Inches(0.8), Inches(1.70), Inches(7.3), Inches(5.25), border_color=ACCENT_CYAN)

    add_card(s13, Inches(8.35), Inches(1.70), Inches(4.15), Inches(5.25),
             "Live Demo & Project Summary",
             [
                 "Static showcase runs zero-cost on GitHub Pages from Phase 4 JSON.",
                 "Companion app.py launches Gradio locally or on Hugging Face Spaces.",
                 "Supports live mic recording or .flac/.wav upload across Config A, B, and C.",
                 "Final Impact: 1.44% LoRA (13.5 MB) delivers -64.94 pts WER & 83.15% T-NEER F1."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="python app.py  |  Project Complete", font_size=11)

    set_speaker_notes(s13,
        "Finally, while this web showcase runs statically on GitHub Pages using our Phase 4 outputs, we also built a companion Gradio app (app.py) "
        "for live inference. You can run it locally with python app.py or deploy it to Hugging Face Spaces by pointing LORA_RAW_REPO and "
        "LORA_SPECAUG_REPO to the saved adapters—allowing anyone to upload or record Yoruba audio and compare Zero-Shot against our LoRA models in real time."
    )

    # =========================================================================
    # SLIDE 14: Live Gradio Demo — Zero-Shot Collapse vs. LoRA Raw
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14)
    add_header(s14, "Live Demo • Gradio Inference", "Live Comparison on 1PE_001_Verse_002: Zero-Shot vs. LoRA Raw", 14)

    lbl_zs = s14.shapes.add_textbox(Inches(0.8), Inches(1.62), Inches(5.7), Inches(0.32))
    p_zs = lbl_zs.text_frame.paragraphs[0]
    p_zs.text = "Config A: Zero-Shot Baseline (Acoustic Collapse)"
    p_zs.font.size = Pt(13)
    p_zs.font.bold = True
    p_zs.font.color.rgb = ACCENT_ROSE

    add_fitted_image(s14, "presentation/gradio_zeroshot.png",
                     Inches(0.8), Inches(1.98), Inches(5.7), Inches(3.25), border_color=ACCENT_ROSE)

    lbl_lr = s14.shapes.add_textbox(Inches(6.8), Inches(1.62), Inches(5.7), Inches(0.32))
    p_lr = lbl_lr.text_frame.paragraphs[0]
    p_lr.text = "Config B: LoRA Raw r=32 (Fluent + T-NEER: Mímọ́)"
    p_lr.font.size = Pt(13)
    p_lr.font.bold = True
    p_lr.font.color.rgb = ACCENT_GREEN

    add_fitted_image(s14, "presentation/gradio_lora_raw.jpg",
                     Inches(6.8), Inches(1.98), Inches(5.7), Inches(3.25), border_color=ACCENT_GREEN)

    add_card(s14, Inches(0.8), Inches(5.45), Inches(11.7), Inches(1.45),
             "Live Demo Proof Point (app.py on 127.0.0.1:7860)",
             [
                 "Identical 24-second spoken Yoruba scripture clip (1PE_001_Verse_002.wav) run live on local Gradio.",
                 "Config A outputs 'ọọọọọ...' repetition loop & 0 entities; Config B recovers fluent Yoruba and detects 'Mímọ́'."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=11)

    set_speaker_notes(s14,
        "To wrap up, here is our live Gradio app running locally on the exact same 24-second Yoruba scripture clip. "
        "On the left, Zero-Shot Whisper-Small collapses into an endless repetition loop and detects zero theological entities. "
        "On the right, switching to our 13.5 MB LoRA Raw adapter immediately produces fluent, diacritic-rich Yoruba and "
        "correctly flags the theological entity 'Mímọ́'. Thank you—I welcome your questions!"
    )

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"Successfully generated v4 PowerPoint presentation at: {output_path}")


if __name__ == "__main__":
    build_presentation()
