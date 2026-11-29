#!/usr/bin/env python3
"""
Generates v3 of the Multi-Modal Audio-Language Alignment PowerPoint presentation (.pptx)
with a 50/50 split between foundational theory (Slides 1-7) and our empirical
BibleTTS Yoruba Whisper-Small + LoRA implementation (Slides 8-14), including
key source code snippets, training notebook screenshot, and saved parameter checkpoints.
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


def build_presentation(output_path="presentation/MultiModal_Audio_Alignment_v3.pptx"):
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
    ACCENT_AMBER = RGBColor(251, 191, 36)   # #FBBF24
    TEXT_PRIMARY = RGBColor(248, 250, 252)  # #F8FAFC
    TEXT_MUTED = RGBColor(148, 163, 184)    # #94A3B8

    TOTAL_SLIDES = 14

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.fill.background()
        return bg

    def add_header(slide, tag_text, title_text, slide_num, category="DEEP LEARNING SEMINAR"):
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
    # PART I: FOUNDATIONS & MULTI-MODAL ALIGNMENT THEORY (SLIDES 1 - 7 | 50%)
    # =========================================================================

    # SLIDE 1: Title & The Modality Disconnect
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    title_box = s1.shapes.add_textbox(Inches(0.9), Inches(0.9), Inches(11.5), Inches(2.0))
    tf1 = title_box.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "Multi-Modal Audio-Language Alignment"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_PRIMARY

    p1_sub = tf1.add_paragraph()
    p1_sub.text = "Theory & Empirical Case Study: Whisper-Small + LoRA on BibleTTS Yoruba"
    p1_sub.font.size = Pt(20)
    p1_sub.font.color.rgb = ACCENT_CYAN
    p1_sub.space_before = Pt(8)

    p1_meta = tf1.add_paragraph()
    p1_meta.text = "Deep Learning Seminar  •  50% Foundations & Architecture  |  50% Implementation, Code & Checkpoints"
    p1_meta.font.size = Pt(12)
    p1_meta.font.color.rgb = TEXT_MUTED
    p1_meta.space_before = Pt(8)

    add_card(s1, Inches(0.9), Inches(3.2), Inches(5.5), Inches(3.5),
             "Continuous Physical Sound",
             [
                 "16,000 samples/sec continuous pressure waveform",
                 "High temporal density encoding emotion, prosody, and tone",
                 "Whisper 80-channel Log-Mel Spectrogram features",
                 "Non-verbal & tonal semantics lost in standard ASCII conversion"
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="Physical Domain: 16 kHz Continuous Audio Wave")

    add_card(s1, Inches(6.9), Inches(3.2), Inches(5.5), Inches(3.5),
             "Discrete Symbolic Language",
             [
                 "~3 tokens/sec discrete causal text sequences",
                 "Standard BPE token vocabularies (|V| ~ 32k - 128k)",
                 "Autoregressive next-token prediction manifold",
                 "Project Goal: Adapt Whisper-Small to tonal Yoruba with LoRA"
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Cognitive Domain: Autoregressive Next-Token Manifold")

    set_speaker_notes(s1,
        "Welcome! This presentation balances 50% foundational multi-modal audio-language alignment theory "
        "and 50% our hands-on implementation: fine-tuning Whisper-Small with LoRA on BibleTTS Yoruba, "
        "including core source code, training notebook execution, saved checkpoints, and empirical results."
    )

    # SLIDE 2: Motivation: Cascade Bottleneck vs End-to-End
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "Motivation & Problem", "Why Align Modalities? The Cascade Tax & Tonal Collapse", 2)

    add_card(s2, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.05),
             "The Traditional Cascade Pipeline",
             [
                 "Pipeline: Audio -> ASR -> Text -> LLM -> Text -> TTS",
                 "Error Compounding: A single misheard phoneme corrupts downstream reasoning.",
                 "Paralinguistic Annihilation: Pitch, emotion, and hesitation are stripped by ASCII tokenization.",
                 "Tonal Collapse: In tonal languages (e.g., Yoruba), stripping pitch & diacritics alters lexical meaning.",
                 "Latency Overhead: Sequential inference across 3 separate neural models."
             ],
             border_color=ACCENT_ROSE, header_color=ACCENT_ROSE,
             formula="Bottleneck: Audio -> ASR -> Text -> LLM")

    add_card(s2, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.05),
             "Direct Acoustic-to-Language Alignment",
             [
                 "Unified Latent Space: Projects continuous acoustic vectors directly into decoder embeddings.",
                 "Preserves Full Acoustic Context: Retains prosody, dialect, and tonal pitch contours.",
                 "Zero-Shot Failure on Low-Resource: Pretrained models collapse into repetition loops on unseen tonal languages.",
                 "PEFT / LoRA Solution: Adapts attention projections efficiently without catastrophic forgetting."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="Direct Mapping: Encoder(Audio) -> Adapter -> Decoder")

    set_speaker_notes(s2,
        "Cascaded pipelines lose paralinguistic cues and compound errors. In tonal languages like Yoruba, "
        "pitch and diacritics carry lexical meaning. Direct acoustic-to-language alignment with LoRA preserves "
        "this acoustic context while adapting to low-resource domains."
    )

    # SLIDE 3: Representing Sound
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Acoustic Representations", "Representing Sound: Continuous Feature Maps vs. Discrete Codecs", 3)

    add_card(s3, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.05),
             "Continuous Foundation Encoders (Whisper / HuBERT)",
             [
                 "80-channel Log-Mel Spectrograms sampled at 16 kHz (3,000 frames per 30s chunk).",
                 "Transformer encoder outputs dense floating-point representations H in R^(T/2 x d_audio).",
                 "Preserves fine-grained acoustic pitch and timbre for tonal disambiguation.",
                 "Used in our pipeline via openai/whisper-small."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="X in R^(80 x 3000) -> Encoder -> H in R^(1500 x 768)")

    add_card(s3, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.05),
             "Discrete Neural Codecs (EnCodec / SoundStream)",
             [
                 "Residual Vector Quantization (RVQ) converts waveforms into discrete integer codebooks.",
                 "Sequence Explosion: 50-100 frames/sec x 8 codebooks = 400-800 tokens/sec.",
                 "Saturates standard LLM context windows and increases quadratic attention cost.",
                 "Quantization introduces reconstruction loss on subtle tonal inflections."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="RVQ Output: 400 - 800 discrete tokens / second")

    set_speaker_notes(s3,
        "Continuous encoders like Whisper preserve floating-point acoustic nuance in 80-channel log-mel spectrograms, "
        "whereas discrete RVQ codecs suffer from sequence explosion (400-800 tokens/sec)."
    )

    # SLIDE 4: The Alignment Bridge & 100 Hz Bottleneck
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "Architecture & Scaling", "The Alignment Bridge & Solving the 100 Hz Bottleneck", 4)

    add_card(s4, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.05),
             "3 Cross-Modal Projection Topologies",
             [
                 "Linear / MLP Adapter: Z = GELU(H * W1) * W2 maps d_audio -> d_LLM with low latency.",
                 "Perceiver Resampler / Q-Former: Fixed learned queries (e.g., N=64) cross-attend to audio frames.",
                 "Gated Cross-Attention: Interleaves audio cross-attention directly inside decoder blocks (Whisper).",
                 "LoRA Adaptation: Injects low-rank updates into q_proj and v_proj attention layers."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="Z = GELU(H * W1) * W2  |  Cross-Attn(Q_text, K_audio, V_audio)")

    add_card(s4, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.05),
             "Taming the 100 Hz Sequence Mismatch",
             [
                 "The Mismatch: 30s audio = 3,000 mel frames vs. ~80 text tokens (~35:1 ratio).",
                 "Quadratic O(L^2) Attention Cost explodes if raw frames enter an LLM unmodified.",
                 "1D Strided Convolutions (stride=2 or 4) compress temporal sequence length by 50-75%.",
                 "Frame Stacking: Groups 4 consecutive 20ms frames into an 80ms vector: R^(T x d) -> R^(T/4 x 4d)."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="3,000 Mel Frames -> Strided Conv -> 1,500 / 750 Tokens")

    set_speaker_notes(s4,
        "Bridging audio and text requires both a projection topology (MLP, Q-Former, or Cross-Attention) "
        "and temporal downsampling to resolve the 35:1 sequence length mismatch."
    )

    # SLIDE 5: Mathematical Objectives & LoRA
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Training Objectives", "Mathematical Objectives: Two-Stage Curriculum & LoRA", 5)

    add_card(s5, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.05),
             "Stage 1 & Stage 2 Alignment Losses",
             [
                 "Stage 1 (Contrastive InfoNCE / CLAP): Pulls matching audio-text pairs together in shared latent space.",
                 "Stage 2 (Autoregressive Cross-Entropy): Trains decoder to predict next token y_i conditioned on audio prefix E_aligned.",
                 "Whisper Seq2Seq Loss: Minimizes negative log-likelihood over Yoruba BPE subword tokens.",
                 "Cosine LR schedule + warmup stabilizes early cross-attention gradients."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="L_AR = - sum log P(y_i | y_<i, E_aligned)")

    add_card(s5, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.05),
             "Parameter-Efficient Fine-Tuning (LoRA)",
             [
                 "Freezes pretrained Whisper-Small weights W_0 to prevent catastrophic forgetting.",
                 "Injects trainable rank-decomposition matrices A and B: W = W_0 + (alpha / r) * B * A.",
                 "Our Config: r = 32, alpha = 64, dropout = 0.05 on (q_proj, v_proj).",
                 "Result: Only 1.44% trainable parameters, fitting comfortably on a single 16 GB Tesla T4 GPU."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="W = W_0 + (64 / 32) * B * A   (1.44% Trainable)")

    set_speaker_notes(s5,
        "Autoregressive cross-entropy combined with LoRA lets us adapt a 244M-parameter Whisper-Small model "
        "by updating only 1.44% of its parameters, preserving pretrained acoustic-linguistic priors."
    )

    # SLIDE 6: Frontier SOTA & Failure Modes
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "SOTA & Failure Modes", "Frontier Implementations & Core Alignment Failure Modes", 6)

    add_card(s6, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.05),
             "Frontier SOTA Systems",
             [
                 "Google AudioPaLM: Unifies ASR, MT, and TTS in a PaLM-2 backbone; outperforms cascades on CoVoST-2.",
                 "Meta SeamlessM4T: Massively multilingual (100+ languages); +3.2 to +5.8 BLEU over cascaded pipelines.",
                 "Alibaba Qwen2-Audio: Native voice interaction retaining >85% accuracy under 10 dB SNR noise."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="SOTA: Unified Multimodal Backbones")

    add_card(s6, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.05),
             "Observed Failure Modes",
             [
                 "Modality Collapse: Strong text prior ignores weak acoustic signals, hallucinating plausible text.",
                 "Acoustic Hallucination Loops: Silence or out-of-domain phonetics trigger endless character/phrase repetition.",
                 "Our Empirical Observation: Zero-shot Whisper-Small produced 'dddddddd...' loops on Yoruba verses!",
                 "Compute Asymmetry: Full pretraining needs A100/H100 clusters; LoRA democratizes adaptation."
             ],
             border_color=ACCENT_ROSE, header_color=ACCENT_ROSE,
             formula="Observed Risk: Zero-Shot Hallucination Loops")

    set_speaker_notes(s6,
        "While frontier models like AudioPaLM and SeamlessM4T show strong multilingual gains, "
        "zero-shot models suffer severe modality collapse and hallucination loops on under-resourced tonal languages—which we directly observed in Yoruba."
    )

    # SLIDE 7: The 12-24 Month Frontier
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Future Trajectory", "The 12–24 Month Frontier: Native Omni-Modality", 7)

    add_card(s7, Inches(0.8), Inches(1.75), Inches(3.7), Inches(5.05),
             "Native Omni-Modality",
             [
                 "Pretrained from Step 0 on interleaved text, audio, and vision tokens.",
                 "Eliminates bolted-on adapters (GPT-4o, Gemini).",
                 "Shared latent manifold removes modality transfer loss."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Horizon 1: Unified Pretraining")

    add_card(s7, Inches(4.8), Inches(1.75), Inches(3.7), Inches(5.05),
             "Full-Duplex Streaming",
             [
                 "Simultaneous listening and speaking with sub-200ms latency.",
                 "Linear State-Space Models (Mamba-2) replace O(L^2) attention.",
                 "Natural conversational turn-taking and interruption handling."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="Horizon 2: Sub-200ms I/O")

    add_card(s7, Inches(8.8), Inches(1.75), Inches(3.7), Inches(5.05),
             "Test-Time Audio Reasoning",
             [
                 "Acoustic Chain-of-Thought before token emission.",
                 "Resolves tonal homophones in low-resource languages.",
                 "Auditory self-correction for theological & named entities."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="Horizon 3: Acoustic CoT")

    set_speaker_notes(s7,
        "Looking ahead, the field is moving toward native omni-modal pretraining, full-duplex streaming with linear SSMs, "
        "and test-time acoustic reasoning. Now let's transition to Part II: 50% of this presentation—what we built and ran."
    )

    # =========================================================================
    # PART II: WHAT WE DID — CODE, NOTEBOOK, CHECKPOINTS & RESULTS (SLIDES 8 - 14 | 50%)
    # =========================================================================

    # SLIDE 8: What We Did — Project Architecture & 3-Way Ablation
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "What We Did • System Design", "Neural Oral Bible Translation: BibleTTS Yoruba + Whisper-LoRA", 8,
               category="PROJECT IMPLEMENTATION")

    add_card(s8, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.05),
             "End-to-End Pipeline & Dataset Splits",
             [
                 "Dataset: BibleTTS Yoruba (Imakandi-Labs/bibletss-yoruba), 48 kHz -> resampled to 16 kHz.",
                 "Duration Filter: 1.0s to 30.0s clips; 80-channel Log-Mel Spectrograms.",
                 "Strict Book-Level Splits (Zero Verse Leakage):",
                 "  • Train: Remaining New Testament books",
                 "  • Validation: Romans (ROM) & 1 Corinthians (1CO)",
                 "  • Held-Out Test: Gospel of John (JHN) + COL, GAL, EPH"
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Base Model: openai/whisper-small (244M Params)")

    add_card(s8, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.05),
             "3-Way Ablation & Evaluation Suite",
             [
                 "Config A (Zero-Shot Baseline): Vanilla openai/whisper-small without fine-tuning.",
                 "Config B (LoRA Raw): LoRA (r=32, alpha=64) trained on raw log-mel features.",
                 "Config C (LoRA + SpecAugment): LoRA + frequency (F=27) & time (T=100) masking.",
                 "Custom Evaluation (src/evaluate.py): Diacritic-preserving & diacritic-stripped WER/CER + T-NEER (24 curated theological entities)."
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="Hardware: Google Colab Tesla T4 (16 GB VRAM, fp16)")

    set_speaker_notes(s8,
        "In Part II, we cover everything we implemented. We built a modular Python pipeline (src/config.py, dataset.py, model.py, train.py, evaluate.py) "
        "to evaluate three configurations on BibleTTS Yoruba using a single Tesla T4 GPU."
    )

    # SLIDE 9: Important Code — Configuration & LoRA Model Injection
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "What We Did • Core Code (1/2)", "Important Code: Hyperparameters, LoRA Injection & SpecAugment", 9,
               category="PROJECT IMPLEMENTATION")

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

    add_code_card(s9, Inches(0.8), Inches(1.75), Inches(5.65), Inches(5.1),
                  "src/config.py — ProjectConfig", code_config,
                  border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO, font_size=9.5)

    add_code_card(s9, Inches(6.85), Inches(1.75), Inches(5.65), Inches(5.1),
                  "src/model.py — LoRA & SpecAugment", code_model,
                  border_color=ACCENT_CYAN, header_color=ACCENT_CYAN, font_size=9.5)

    set_speaker_notes(s9,
        "Here are the core configuration and model-building modules. ProjectConfig centralizes LoRA rank r=32, alpha=64 "
        "targeting q_proj and v_proj, effective batch size 32 (8 x 4 grad accumulation), and 6 epochs in fp16. "
        "build_whisper_lora_model wraps WhisperForConditionalGeneration with PEFT get_peft_model."
    )

    # SLIDE 10: Important Code — Training Loop & Checkpoint Saving
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "What We Did • Core Code (2/2)", "Important Code: Seq2SeqTrainer Pipeline & Adapter Saving", 10,
               category="PROJECT IMPLEMENTATION")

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

# Evaluate without SpecAugment & save best LoRA adapter
trainer.data_collator = eval_collator
test_metrics = trainer.evaluate(eval_dataset=test_dataset, metric_key_prefix="test")
adapter_dir = os.path.join(output_dir, "best_adapter")
model.save_pretrained(adapter_dir)
processor.save_pretrained(adapter_dir)"""

    add_code_card(s10, Inches(0.8), Inches(1.75), Inches(8.1), Inches(5.1),
                  "src/train.py — Training, Evaluation & Saving best_adapter", code_train,
                  border_color=ACCENT_GREEN, header_color=ACCENT_GREEN, font_size=9.5)

    add_card(s10, Inches(9.15), Inches(1.75), Inches(3.35), Inches(5.1),
             "Key Engineering Details",
             [
                 "Separate Collators: SpecAugment applied only during training, disabled for eval/test.",
                 "Best Model Selection: Tracks validation WER every epoch (greater_is_better=False).",
                 "Lightweight Checkpoints: Saves only LoRA adapter weights + processor (~13.5 MB).",
                 "Reproducible: Deterministic seeds via set_seed(42)."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Output: lora_raw & best_adapter", font_size=11)

    set_speaker_notes(s10,
        "In src/train.py, we use Hugging Face Seq2SeqTrainer with cosine learning rate scheduling, "
        "generative evaluation each epoch (predict_with_generate=True), and automatic checkpointing of the best WER model. "
        "Finally, we switch to eval_collator (no SpecAugment) for test evaluation and save the LoRA adapter and processor."
    )

    # SLIDE 11: Training Notebook Screen
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "What We Did • Training Notebook", "Colab Training Notebook: 01_whisper_lora_training.ipynb", 11,
               category="PROJECT IMPLEMENTATION")

    nb_img = "presentation/training notebook.png"
    add_fitted_image(s11, nb_img, Inches(0.8), Inches(1.75), Inches(8.2), Inches(5.1), border_color=ACCENT_CYAN)

    add_card(s11, Inches(9.25), Inches(1.75), Inches(3.25), Inches(5.1),
             "Notebook Workflow",
             [
                 "Environment: Google Colab Tesla T4 (16 GB VRAM).",
                 "Cell 1: GPU verification (!nvidia-smi), repo clone, and pip install.",
                 "Cell 3: Imports ProjectConfig, dataset loaders, evaluation metrics, and LoRA builder.",
                 "Runs Config A (Zero-Shot), Config B (LoRA Raw), and Config C (LoRA + SpecAugment).",
                 "Includes side-by-side audio playback & T-NEER audit."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="notebooks/01_whisper_lora_training.ipynb", font_size=11)

    set_speaker_notes(s11,
        "This screenshot shows our training notebook (01_whisper_lora_training.ipynb) in the repository. "
        "It orchestrates GPU setup, dependency installation, and all three experimental configurations on a Google Colab Tesla T4."
    )

    # SLIDE 12: Saved Parameters & Parameters LoRA Raw Screens
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "What We Did • Saved Checkpoints", "Saved Parameters: best_adapter & lora_raw Artifacts", 12,
               category="PROJECT IMPLEMENTATION")

    # Left: Saved Parameters (best_adapter)
    lbl_left = s12.shapes.add_textbox(Inches(0.8), Inches(1.65), Inches(5.7), Inches(0.32))
    p_l = lbl_left.text_frame.paragraphs[0]
    p_l.text = "Saved Parameters (deepwork_checkpoints > best_adapter)"
    p_l.font.size = Pt(13)
    p_l.font.bold = True
    p_l.font.color.rgb = ACCENT_CYAN

    add_fitted_image(s12, "presentation/saved parameters.png",
                     Inches(0.8), Inches(2.02), Inches(5.7), Inches(2.8), border_color=ACCENT_CYAN)

    # Right: Parameters LoRA Raw (lora_raw)
    lbl_right = s12.shapes.add_textbox(Inches(6.8), Inches(1.65), Inches(5.7), Inches(0.32))
    p_r = lbl_right.text_frame.paragraphs[0]
    p_r.text = "Parameters LoRA Raw (deepwork_checkpoints > lora_raw)"
    p_r.font.size = Pt(13)
    p_r.font.bold = True
    p_r.font.color.rgb = ACCENT_GREEN

    add_fitted_image(s12, "presentation/Parameters LoRA raw.png",
                     Inches(6.8), Inches(2.02), Inches(5.7), Inches(2.8), border_color=ACCENT_GREEN)

    # Bottom summary card
    add_card(s12, Inches(0.8), Inches(5.05), Inches(11.7), Inches(1.85),
             "Checkpoint Artifact Breakdown (Google Drive Persistence)",
             [
                 "adapter_model.safetensors (13.5 MB): Trained LoRA low-rank matrices (vs. ~967 MB full Whisper-Small fp32 weights).",
                 "adapter_config.json (1 KB): Stores r=32, lora_alpha=64, target_modules=['q_proj', 'v_proj'], lora_dropout=0.05.",
                 "tokenizer.json (3.7 MB), tokenizer_config.json (2 KB), processor_config.json (409 B): Complete Yoruba inference bundle."
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO, font_size=11)

    set_speaker_notes(s12,
        "Here are the actual saved checkpoint directories in Google Drive: best_adapter and lora_raw. "
        "Notice how compact the LoRA adapter is: adapter_model.safetensors is only 13.5 MB, paired with adapter_config.json "
        "and the Whisper tokenizer/processor files for reproducible inference."
    )

    # SLIDE 13: Empirical Results — BibleTTS Yoruba ASR & T-NEER
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_header(s13, "What We Did • Empirical Results", "BibleTTS Yoruba ASR: 3-Way Ablation & T-NEER Audit", 13,
               category="PROJECT IMPLEMENTATION")

    add_card(s13, Inches(0.8), Inches(1.75), Inches(3.7), Inches(5.05),
             "Config A: Zero-Shot Baseline",
             [
                 "WER: 113.45% (109.36% no-tone)",
                 "CER: 81.63% (71.34% no-tone)",
                 "T-NEER F1: 0.00% (0 / 104 TP)",
                 "Failure Mode: Complete acoustic collapse ('dddd...' loops) & phonetic gibberish."
             ],
             border_color=ACCENT_ROSE, header_color=ACCENT_ROSE,
             formula="Baseline: 0 / 104 Theological Entities")

    add_card(s13, Inches(4.8), Inches(1.75), Inches(3.7), Inches(5.05),
             "Config B: LoRA Raw (r=32)",
             [
                 "WER: 48.51% (-64.94 pts vs. Baseline)",
                 "WER No-Tone: 39.49% (+9.02 diacritic gap)",
                 "CER: 18.02% (12.98% no-tone)",
                 "T-NEER: 100.00% Prec | 71.15% Rec | 83.15% F1 (74 / 104 TP)"
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Best WER (48.51%) & T-NEER F1 (83.15%)")

    add_card(s13, Inches(8.8), Inches(1.75), Inches(3.7), Inches(5.05),
             "Config C: LoRA + SpecAugment",
             [
                 "WER: 49.96% (40.23% no-tone)",
                 "CER: 17.44% (-64.19 pts, best overall)",
                 "CER No-Tone: 11.60% (+5.84 diacritic gap)",
                 "T-NEER: 98.63% Prec | 69.23% Rec | 81.36% F1 (72 / 104 TP)"
             ],
             border_color=ACCENT_GREEN, header_color=ACCENT_GREEN,
             formula="Best CER: 17.44% (11.60% No-Tone)")

    set_speaker_notes(s13,
        "Across held-out test books (COL, GAL, EPH), Config B (LoRA Raw) achieved the best WER (48.51%, down 64.94 points) "
        "and best T-NEER F1 (83.15% with 100% precision). Config C (LoRA + SpecAugment) achieved the lowest CER at 17.44%. "
        "Comparing raw vs. no-tone metrics reveals a ~9-point WER gap purely from Yoruba diacritics and tone marks."
    )

    # SLIDE 14: Qualitative Error Analysis & Key Takeaways
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14)
    add_header(s14, "What We Did • Qualitative & Synthesis", "Yoruba Verse Diffs & Core Project Takeaways", 14,
               category="PROJECT IMPLEMENTATION")

    add_card(s14, Inches(0.8), Inches(1.75), Inches(5.7), Inches(5.05),
             "Qualitative Verse Diffs (EPH_001_013 & COL_001_014)",
             [
                 "EPH_001_013 Ground Truth: Ogo ni fun Olorun ati Baba Jesu Kristi Oluwa wa...",
                 "Zero-Shot Baseline: dddddddddddddddddddd... (complete collapse)",
                 "LoRA Raw: Igo ni fun olorun ati baba Jesu Kristi Oluwa wa... (theological terms recovered)",
                 "COL_001_014 Zero-Shot: at'yarng dolon o babawa (x8 repetition loop)",
                 "COL_001_014 LoRA Raw: Si awon eni mimo ... Olorun baba wa. (coherent & accurate)"
             ],
             border_color=ACCENT_INDIGO, header_color=ACCENT_INDIGO,
             formula="Hallucination Loops Eliminated", font_size=11)

    add_card(s14, Inches(6.8), Inches(1.75), Inches(5.7), Inches(5.05),
             "Synthesis & Next Steps",
             [
                 "1.44% Trainable Params (13.5 MB LoRA) transformed an unusable zero-shot model into a reliable Yoruba ASR.",
                 "T-NEER Precision jumped from 0% to 100.00% (74/104 entities recovered).",
                 "Diacritic Bottleneck: ~9 pts of remaining WER stems from tone/underdot placement—motivating tonal post-processing or larger encoders.",
                 "Universal Paradigm: Continuous Encoder -> LoRA Adapter -> Autoregressive Decoder."
             ],
             border_color=ACCENT_CYAN, header_color=ACCENT_CYAN,
             formula="Project Complete • Reproducible & Deployed", font_size=11)

    set_speaker_notes(s14,
        "Qualitatively, LoRA Raw completely eliminates Whisper's zero-shot hallucination loops and recovers critical "
        "theological entities like Olorun, Oluwa, and Emi Mimo. Thank you for listening—happy to take questions!"
    )

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"Successfully generated v3 PowerPoint presentation at: {output_path}")


if __name__ == "__main__":
    build_presentation()
