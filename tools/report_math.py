"""Render the supported TeX subset identically in both report readers."""
import html
import re


CODE_SPAN_RE = re.compile(r"(```[\s\S]*?```|~~~[\s\S]*?~~~|`[^`\n]+`)")
BLOCK_MATH_RE = re.compile(r"\$\$([\s\S]{1,1200}?)\$\$")
INLINE_MATH_RE = re.compile(r"(?<![\\$\d])\$([^\$\n|]{1,160}?)\$(?![\d])")

LATEX_SYMBOLS = [
    ("leftrightarrow", "↔"), ("Leftrightarrow", "⇔"), ("longrightarrow", "⟶"), ("Longrightarrow", "⟹"),
    ("longleftarrow", "⟵"), ("rightarrow", "→"), ("Rightarrow", "⇒"), ("leftarrow", "←"), ("Leftarrow", "⇐"),
    ("mapsto", "↦"), ("uparrow", "↑"), ("downarrow", "↓"), ("to", "→"),
    ("geqslant", "≥"), ("leqslant", "≤"), ("geq", "≥"), ("ge", "≥"), ("leq", "≤"), ("le", "≤"),
    ("neq", "≠"), ("ne", "≠"), ("approx", "≈"), ("equiv", "≡"), ("sim", "∼"), ("simeq", "≃"), ("propto", "∝"),
    ("times", "×"), ("div", "÷"), ("cdot", "·"), ("pm", "±"), ("mp", "∓"), ("ast", "∗"), ("star", "⋆"),
    ("infty", "∞"), ("sum", "∑"), ("prod", "∏"), ("int", "∫"), ("partial", "∂"), ("nabla", "∇"),
    ("forall", "∀"), ("exists", "∃"), ("in", "∈"), ("notin", "∉"), ("subset", "⊂"), ("subseteq", "⊆"),
    ("cup", "∪"), ("cap", "∩"), ("emptyset", "∅"), ("therefore", "∴"), ("because", "∵"),
    ("varepsilon", "ε"), ("vartheta", "ϑ"), ("varpi", "ϖ"), ("varrho", "ϱ"), ("varsigma", "ς"), ("varphi", "φ"),
    ("alpha", "α"), ("beta", "β"), ("gamma", "γ"), ("delta", "δ"), ("epsilon", "ε"), ("zeta", "ζ"),
    ("eta", "η"), ("theta", "θ"), ("iota", "ι"), ("kappa", "κ"), ("lambda", "λ"), ("mu", "μ"),
    ("nu", "ν"), ("xi", "ξ"), ("pi", "π"), ("rho", "ρ"), ("sigma", "σ"), ("tau", "τ"),
    ("upsilon", "υ"), ("phi", "φ"), ("chi", "χ"), ("psi", "ψ"), ("omega", "ω"),
    ("Gamma", "Γ"), ("Delta", "Δ"), ("Theta", "Θ"), ("Lambda", "Λ"), ("Xi", "Ξ"), ("Pi", "Π"),
    ("Sigma", "Σ"), ("Upsilon", "Υ"), ("Phi", "Φ"), ("Psi", "Ψ"), ("Omega", "Ω"),
]
LATEX_CMD_CHECK = re.compile(
    r"\\(" + "|".join(k for k, _ in LATEX_SYMBOLS)
    + r"|frac|dfrac|tfrac|sqrt|text|textbf|mathrm|mathbf|mathit|mathcal|mathbb|operatorname|left|right|quad|qquad|%)"
    + r"(?![A-Za-z])"
)
LATEX_SYM_RES = [(re.compile(r"\\" + k + r"(?![A-Za-z])"), v) for k, v in LATEX_SYMBOLS]
PURE_MATH_EXPR = re.compile(r"[A-Za-z\u0370-\u03ff][A-Za-z0-9\u4e00-\u9fff_^{}\s=<>+\-*/(),.%:;|~]*")


def _wrap_term(s):
    s = s.strip()
    if re.search(r"(?<!^)[+\-]", s) and not (s.startswith("(") and s.endswith(")")):
        return "(%s)" % s
    return s


def _tex_to_html(expr):
    s = expr.strip()
    s = re.sub(r"\\(left|right)\s*([()\[\]|.])", lambda m: "" if m.group(2) == "." else m.group(2), s)
    s = re.sub(r"\\(left|right)\s*\\([{}])", r"\2", s)
    s = s.replace(r"\%", "%").replace(r"\_", "_").replace(r"\!", "").replace(r"\,", " ").replace(r"\;", " ")
    s = re.sub(r"\\q?quad(?![A-Za-z])", "  ", s)
    for _ in range(6):
        ns = re.sub(r"\\(?:d|t)?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}",
                    lambda m: "%s / %s" % (_wrap_term(m.group(1)), _wrap_term(m.group(2))), s)
        ns = re.sub(r"\\sqrt\s*\{([^{}]*)\}",
                    lambda m: "√(%s)" % m.group(1).strip() if len(m.group(1).strip()) > 2 else "√" + m.group(1).strip(), ns)
        ns = re.sub(r"\\(?:textbf|mathbf)\s*\{([^{}]*)\}", lambda m: "\x01B\x02%s\x01/B\x02" % m.group(1), ns)
        ns = re.sub(r"\\(?:text|mathrm|mathit|mathcal|mathbb|operatorname)\s*\{([^{}]*)\}", lambda m: m.group(1), ns)
        if ns == s:
            break
        s = ns
    for rx, val in LATEX_SYM_RES:
        s = rx.sub(val, s)
    s = html.escape(s, quote=False)
    for _ in range(4):
        ns = re.sub(r"_\s*\{([^{}]+)\}", lambda m: "\x01SUB\x02%s\x01/SUB\x02" % m.group(1), s)
        ns = re.sub(r"\^\s*\{([^{}]+)\}", lambda m: "\x01SUP\x02%s\x01/SUP\x02" % m.group(1), ns)
        if ns == s:
            break
        s = ns
    s = re.sub(r"_([A-Za-z0-9\u4e00-\u9fff])", lambda m: "\x01SUB\x02%s\x01/SUB\x02" % m.group(1), s)
    s = re.sub(r"\^([A-Za-z0-9+\-∗])", lambda m: "\x01SUP\x02%s\x01/SUP\x02" % m.group(1), s)
    s = s.replace("{", "").replace("}", "")
    s = s.replace("_", "&#95;").replace("*", "&#42;")
    s = (s.replace("\x01B\x02", "<b>").replace("\x01/B\x02", "</b>")
          .replace("\x01SUB\x02", "<sub>").replace("\x01/SUB\x02", "</sub>")
          .replace("\x01SUP\x02", "<sup>").replace("\x01/SUP\x02", "</sup>"))
    return s


def _is_inline_latex(expr):
    s = expr.strip()
    if not s or s[0].isdigit() or expr[0].isspace() or expr[-1].isspace():
        # 允许 $\rightarrow$ 等以反斜杠开头的命令，排除 $ 100 $ 或 $100...$ 美元金额
        if not LATEX_CMD_CHECK.search(s):
            return False
    if LATEX_CMD_CHECK.search(s):
        return True
    if not s[0].isalpha():
        return False
    if len(s) <= 32 and PURE_MATH_EXPR.fullmatch(s):
        # 排除长串纯英文散文，只放行单字母变量或含运算符/上下标的数学式
        if len(s) <= 3 or re.search(r"[_^=<>+\-*/%]", s):
            return True
    return False


def render_math(text):
    parts = CODE_SPAN_RE.split(text)
    for idx in range(0, len(parts), 2):
        seg = parts[idx]
        seg = BLOCK_MATH_RE.sub(lambda m: '\n\n<div class="math">%s</div>\n\n' % _tex_to_html(m.group(1)), seg)
        seg = INLINE_MATH_RE.sub(lambda m: _tex_to_html(m.group(1)) if _is_inline_latex(m.group(1)) else m.group(0), seg)
        parts[idx] = seg
    return "".join(parts)
