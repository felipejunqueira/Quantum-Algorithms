#!/usr/bin/env python3
"""
Generator for high-resolution, presentation-scale Grover simulation steps (0 to 7).
Designed with optimized vertical proportion (~1.35:1) to occupy the blank space
on Page 1 of the cheat sheet, with large fonts, thick glowing stems, and punchy headers.
"""

import sys
import subprocess
import os

STEPS_DATA = [
    {
        "id": 0,
        "badge": "PASSO 0 • INÍCIO (H)",
        "badge_class": "bg-sky-500/20 text-sky-400 border-sky-500/30",
        "title": "Superposição Uniforme (Porta Hadamard)",
        "type": "init",
        "target_amp": 0.25,
        "other_amp": 0.25,
        "mean": 0.25,
        "prev_target_amp": None,
        "prev_other_amp": None,
        "filename": "grover_1_superposicao.png"
    },
    {
        "id": 1,
        "badge": "1ª RODADA • ORÁCULO",
        "badge_class": "bg-rose-500/20 text-rose-400 border-rose-500/30",
        "title": "Oráculo marca o |0101⟩ (Inverte para baixo)",
        "type": "oracle",
        "target_amp": -0.25,
        "other_amp": 0.25,
        "mean": 0.21875,
        "prev_target_amp": 0.25,
        "prev_other_amp": 0.25,
        "filename": "grover_2_oraculo1.png"
    },
    {
        "id": 2,
        "badge": "1ª RODADA • DIFUSOR",
        "badge_class": "bg-sky-500/20 text-sky-400 border-sky-500/30",
        "title": "Difusor espelha todos na linha da Média",
        "type": "diffuser",
        "target_amp": 0.6875,
        "other_amp": 0.1875,
        "mean": 0.21875,
        "prev_target_amp": -0.25,
        "prev_other_amp": 0.25,
        "filename": "grover_3_difusor1.png"
    },
    {
        "id": 3,
        "badge": "2ª RODADA • ORÁCULO",
        "badge_class": "bg-rose-500/20 text-rose-400 border-rose-500/30",
        "title": "Oráculo inverte o |0101⟩ para o fundo",
        "type": "oracle",
        "target_amp": -0.6875,
        "other_amp": 0.1875,
        "mean": 0.1328125,
        "prev_target_amp": 0.6875,
        "prev_other_amp": 0.1875,
        "filename": "grover_4_oraculo2.png"
    },
    {
        "id": 4,
        "badge": "2ª RODADA • DIFUSOR",
        "badge_class": "bg-sky-500/20 text-sky-400 border-sky-500/30",
        "title": "Difusor espelha e |0101⟩ explode para cima",
        "type": "diffuser",
        "target_amp": 0.953125,
        "other_amp": 0.078125,
        "mean": 0.1328125,
        "prev_target_amp": -0.6875,
        "prev_other_amp": 0.1875,
        "filename": "grover_5_difusor2.png"
    },
    {
        "id": 5,
        "badge": "3ª RODADA • ORÁCULO",
        "badge_class": "bg-rose-500/20 text-rose-400 border-rose-500/30",
        "title": "Oráculo joga o |0101⟩ na amplitude mínima",
        "type": "oracle",
        "target_amp": -0.953125,
        "other_amp": 0.078125,
        "mean": 0.013671875,
        "prev_target_amp": 0.953125,
        "prev_other_amp": 0.078125,
        "filename": "grover_6_oraculo3.png"
    },
    {
        "id": 6,
        "badge": "3ª RODADA • PICO ÓTIMO 🏆",
        "badge_class": "bg-emerald-500/20 text-emerald-400 border-emerald-500/30",
        "title": "Difusor atinge Probabilidade Máxima (96.1%)",
        "type": "diffuser",
        "target_amp": 0.98046875,
        "other_amp": -0.05078125,
        "mean": 0.013671875,
        "prev_target_amp": -0.953125,
        "prev_other_amp": 0.078125,
        "filename": "grover_7_difusor3_max.png"
    },
    {
        "id": 7,
        "badge": "BÔNUS • OVER-ROTATION ⚠️",
        "badge_class": "bg-amber-500/20 text-amber-400 border-amber-500/30",
        "title": "4ª Rodada (Passou do ponto): Prob. cai!",
        "type": "over",
        "target_amp": 0.7626953125,
        "other_amp": -0.1669921875,
        "mean": -0.10888671875,
        "prev_target_amp": -0.98046875,
        "prev_other_amp": -0.05078125,
        "filename": "grover_8_over_rotation.png"
    }
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&family=JetBrains+Mono:wght@500;700;800;900&display=swap" rel="stylesheet">
    <style>
        body {{
            font-family: 'Inter', sans-serif;
            background-color: #0b0f19;
            color: #f1f5f9;
            margin: 0;
            padding: 10px;
            box-sizing: border-box;
            width: 1080px;
            height: 800px;
            overflow: hidden;
        }}
        .mono {{
            font-family: 'JetBrains Mono', monospace;
        }}
    </style>
</head>
<body class="flex flex-col justify-between">
    <div class="w-full h-full bg-slate-900 border-2 border-slate-700/90 rounded-2xl p-4 flex flex-col justify-between shadow-2xl">
        
        <!-- Header -->
        <div class="flex items-center justify-between border-b border-slate-800 pb-2.5">
            <div class="flex items-center gap-3">
                <span class="px-3.5 py-1.5 text-xs font-black uppercase tracking-wider border rounded-lg mono {badge_class}">
                    {badge}
                </span>
                <h1 class="text-lg font-black text-white whitespace-nowrap">{title}</h1>
            </div>
            
            <div class="flex items-center gap-2.5 bg-slate-950 border border-slate-800 px-4 py-1.5 rounded-xl">
                <span class="text-xs uppercase tracking-wider text-slate-400 font-bold">Prob. |0101⟩:</span>
                <span class="text-3xl font-black text-emerald-400 mono">{prob_target:.2f}%</span>
            </div>
        </div>

        <!-- Legend -->
        <div class="flex items-center justify-between text-xs py-1 px-1">
            <div class="flex items-center gap-4">
                <div class="flex items-center gap-2">
                    <span class="w-4 h-4 rounded-full bg-emerald-400 inline-block shadow-[0_0_10px_#34d399]"></span>
                    <span class="text-slate-200 font-bold text-sm">Alvo <strong class="mono text-emerald-400">|0101⟩</strong> (<span class="mono text-emerald-300 font-bold">{target_amp:+.3f}</span>)</span>
                </div>
                <div class="flex items-center gap-2">
                    <span class="w-4 h-4 rounded-full bg-sky-400 inline-block"></span>
                    <span class="text-slate-300 font-semibold text-sm">Outros 15 estados (<span class="mono text-sky-300 font-bold">{other_amp:+.3f}</span>)</span>
                </div>
                <div class="flex items-center gap-2">
                    <span class="w-7 h-0.5 border-b-2 border-dashed border-amber-400 inline-block"></span>
                    <span class="text-amber-300 font-bold text-sm">Linha da Média (<span class="mono font-bold">{mean:+.3f}</span>)</span>
                </div>
            </div>
            {mirror_html}
        </div>

        <!-- Canvas -->
        <div class="w-full flex-1 relative min-h-0">
            <canvas id="groverCanvas" class="w-full h-full block"></canvas>
        </div>
    </div>

    <script>
        const targetAmp = {target_amp};
        const otherAmp = {other_amp};
        const mean = {mean};
        const isDiffuser = {is_diffuser};
        const prevTargetAmp = {prev_target_amp_js};
        const prevOtherAmp = {prev_other_amp_js};

        const canvas = document.getElementById('groverCanvas');
        const ctx = canvas.getContext('2d');

        function render() {{
            const rect = canvas.getBoundingClientRect();
            const dpr = 2; // High DPI
            canvas.width = rect.width * dpr;
            canvas.height = rect.height * dpr;
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

            const width = rect.width;
            const height = rect.height;

            const padLeft = 70;
            const padRight = 42;
            const padTop = 32;
            const padBottom = 48;

            const plotW = width - padLeft - padRight;
            const plotH = height - padTop - padBottom;
            const zeroY = padTop + plotH / 2;
            const maxAmpScale = 1.08;
            const ampToY = (amp) => zeroY - (amp / maxAmpScale) * (plotH / 2);

            // Grid lines
            const gridLevels = [1.0, 0.5, 0, -0.5, -1.0];
            ctx.font = '700 13.5px "JetBrains Mono", monospace';
            ctx.textAlign = 'right';
            ctx.textBaseline = 'middle';

            gridLevels.forEach(level => {{
                const y = ampToY(level);
                ctx.beginPath();
                ctx.moveTo(padLeft, y);
                ctx.lineTo(width - padRight, y);
                if (level === 0) {{
                    ctx.strokeStyle = '#94a3b8';
                    ctx.lineWidth = 2.6;
                    ctx.setLineDash([]);
                }} else {{
                    ctx.strokeStyle = 'rgba(148, 163, 184, 0.22)';
                    ctx.lineWidth = 1.2;
                    ctx.setLineDash([6, 6]);
                }}
                ctx.stroke();

                ctx.fillStyle = level === 0 ? '#f8fafc' : '#94a3b8';
                const label = level > 0 ? `+${{level.toFixed(1)}}` : level.toFixed(1);
                ctx.fillText(label, padLeft - 12, y);
            }});
            ctx.setLineDash([]);

            // Mean line
            const meanY = ampToY(mean);
            ctx.save();
            ctx.beginPath();
            ctx.moveTo(padLeft, meanY);
            ctx.lineTo(width - padRight, meanY);
            ctx.strokeStyle = '#fbbf24';
            ctx.lineWidth = 3.4;
            ctx.setLineDash([10, 7]);
            ctx.stroke();

            const meanLabel = `Média: ${{mean >= 0 ? '+' : ''}}${{mean.toFixed(3)}}`;
            ctx.font = '800 13.5px "JetBrains Mono", monospace';
            const textW = ctx.measureText(meanLabel).width + 20;
            const badgeX = width - padRight - textW - 4;
            const badgeY = meanY - 26;

            ctx.fillStyle = 'rgba(251, 191, 36, 0.25)';
            ctx.strokeStyle = 'rgba(251, 191, 36, 0.8)';
            ctx.lineWidth = 1.4;
            ctx.setLineDash([]);
            ctx.beginPath();
            ctx.roundRect(badgeX, badgeY, textW, 23, 6);
            ctx.fill();
            ctx.stroke();

            ctx.fillStyle = '#fef08a';
            ctx.textAlign = 'left';
            ctx.fillText(meanLabel, badgeX + 10, badgeY + 12);
            ctx.restore();

            // 16 Stems
            const slotW = plotW / 16;
            for (let i = 0; i < 16; i++) {{
                const isTarget = (i === 5);
                const x = padLeft + slotW * (i + 0.5);
                const currentAmp = isTarget ? targetAmp : otherAmp;
                const y = ampToY(currentAmp);

                // Diffuser ghost
                if (isDiffuser && prevTargetAmp !== null) {{
                    const prevAmp = isTarget ? prevTargetAmp : prevOtherAmp;
                    const prevY = ampToY(prevAmp);
                    if (isTarget || i === 2 || i === 11) {{
                        ctx.save();
                        ctx.beginPath();
                        ctx.moveTo(x, prevY);
                        ctx.lineTo(x, y);
                        ctx.strokeStyle = isTarget ? 'rgba(52, 211, 153, 0.6)' : 'rgba(56, 189, 248, 0.35)';
                        ctx.lineWidth = 2.5;
                        ctx.setLineDash([4, 4]);
                        ctx.stroke();

                        ctx.beginPath();
                        ctx.arc(x, prevY, isTarget ? 7.5 : 4.5, 0, Math.PI * 2);
                        ctx.fillStyle = isTarget ? 'rgba(251, 113, 133, 0.7)' : 'rgba(148, 163, 184, 0.5)';
                        ctx.fill();
                        ctx.restore();
                    }}
                }}

                // Stem line
                ctx.save();
                ctx.beginPath();
                ctx.moveTo(x, zeroY);
                ctx.lineTo(x, y);
                if (isTarget) {{
                    ctx.strokeStyle = currentAmp >= 0 ? '#10b981' : '#fb7185';
                    ctx.lineWidth = 9.5;
                    ctx.shadowColor = currentAmp >= 0 ? '#10b981' : '#fb7185';
                    ctx.shadowBlur = 18;
                }} else {{
                    ctx.strokeStyle = currentAmp >= 0 ? '#38bdf8' : '#94a3b8';
                    ctx.lineWidth = 4.4;
                }}
                ctx.lineCap = 'round';
                ctx.stroke();

                // Circle head
                ctx.beginPath();
                ctx.arc(x, y, isTarget ? 11 : 5.5, 0, Math.PI * 2);
                if (isTarget) {{
                    ctx.fillStyle = currentAmp >= 0 ? '#34d399' : '#fda4af';
                }} else {{
                    ctx.fillStyle = currentAmp >= 0 ? '#7dd3fc' : '#cbd5e1';
                }}
                ctx.fill();
                ctx.restore();

                // Target text value
                if (isTarget) {{
                    ctx.save();
                    ctx.font = '900 18px "JetBrains Mono", monospace';
                    ctx.textAlign = 'center';
                    const valText = `${{currentAmp >= 0 ? '+' : ''}}${{currentAmp.toFixed(2)}}`;
                    const labelOffsetY = currentAmp >= 0 ? y - 18 : y + 26;
                    ctx.fillStyle = currentAmp >= 0 ? '#6ee7b7' : '#fda4af';
                    ctx.fillText(valText, x, labelOffsetY);
                    ctx.restore();
                }}

                // Bottom binary label
                const binStr = i.toString(2).padStart(4, '0');
                ctx.save();
                ctx.font = isTarget ? '800 13.5px "JetBrains Mono", monospace' : '600 12px "JetBrains Mono", monospace';
                ctx.textAlign = 'center';
                ctx.fillStyle = isTarget ? '#34d399' : '#94a3b8';
                const labelY = height - 14;
                ctx.fillText(isTarget ? `|${{binStr}}⟩` : binStr, x, labelY);

                if (isTarget) {{
                    ctx.font = '800 11.5px "Inter", sans-serif';
                    ctx.fillStyle = '#10b981';
                    ctx.fillText('ALVO (5)', x, labelY - 17);
                }}
                ctx.restore();
            }}
        }}

        window.onload = () => {{
            render();
        }};
    </script>
</body>
</html>
"""

def generate_step(step_idx: int, output_dir: str):
    step = STEPS_DATA[step_idx]
    prob_target = step["target_amp"] ** 2 * 100
    is_diffuser = "true" if step["type"] in ("diffuser", "over") else "false"
    prev_target_amp_js = "null" if step["prev_target_amp"] is None else str(step["prev_target_amp"])
    prev_other_amp_js = "null" if step["prev_other_amp"] is None else str(step["prev_other_amp"])
    
    if step["type"] in ("diffuser", "over"):
        mirror_html = '<div class="flex items-center gap-1.5 px-3 py-1 rounded-full bg-amber-500/20 border border-amber-500/40 text-amber-300 text-xs font-bold"><span>🪞 Espelhando na linha da média</span></div>'
    else:
        mirror_html = ''

    html_content = HTML_TEMPLATE.format(
        badge_class=step["badge_class"],
        badge=step["badge"],
        title=step["title"],
        prob_target=prob_target,
        target_amp=step["target_amp"],
        other_amp=step["other_amp"],
        mean=step["mean"],
        mirror_html=mirror_html,
        is_diffuser=is_diffuser,
        prev_target_amp_js=prev_target_amp_js,
        prev_other_amp_js=prev_other_amp_js
    )

    tmp_html = f"/tmp/grover_step_{step_idx}.html"
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    output_path = os.path.join(output_dir, step["filename"])
    cmd = [
        "google-chrome",
        "--headless",
        "--disable-gpu",
        "--force-device-scale-factor=2",
        f"--screenshot={output_path}",
        "--window-size=1080,800",
        f"file://{tmp_html}"
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode == 0 and os.path.exists(output_path):
        print(f"Step {step_idx} ({step['badge']}) successfully generated -> {output_path} ({os.path.getsize(output_path)} bytes)")
    else:
        print(f"Error generating step {step_idx}: {res.stderr.decode('utf-8')}")

if __name__ == "__main__":
    out_dir = "/home/felipe/mycodes/iniciacao_cientifica_poster/folha_cola/images"
    if len(sys.argv) > 1:
        step_args = [int(x) for x in sys.argv[1:]]
        for s in step_args:
            generate_step(s, out_dir)
    else:
        for s in range(8):
            generate_step(s, out_dir)
