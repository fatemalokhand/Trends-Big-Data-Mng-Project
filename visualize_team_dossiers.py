from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'outputs' / 'phase5'
NAVY = '#173B42'
TEAL = '#287D80'

def label(value):
    return str(value).replace('_', ' ').capitalize()

def subset(df, team, competition):
    return df[(df.team == team) & (df.competition == competition)].copy()

def leaders(df, col):
    top = df[df['count'] == df['count'].max()]
    return ' / '.join(label(x) for x in top[col]) + f" ({int(top.iloc[0]['count'])}/{int(top.iloc[0]['sample_size'])} each)" if len(top)>1 else f"{label(top.iloc[0][col])} ({int(top.iloc[0]['count'])}/{int(top.iloc[0]['sample_size'])})"

def chart(df, col, title, path):
    df = df.sort_values('count', ascending=True)
    fig, ax = plt.subplots(figsize=(5.1, 2.65))
    bars = ax.barh([label(x) for x in df[col]], df.percentage, color=TEAL, height=.62)
    ax.set_xlim(0, 115)
    ax.set_xticks([0,25,50,75,100], ['0%','25%','50%','75%','100%'])
    ax.tick_params(axis='both', labelsize=8, length=0)
    for bar, (_, r) in zip(bars, df.iterrows()):
        ax.text(bar.get_width()+2, bar.get_y()+bar.get_height()/2, f"{r.percentage:.1f}% ({int(r['count'])})", va='center', fontsize=8)
    ax.set_title(title, loc='left', fontsize=11, fontweight='bold', color=NAVY)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='x', alpha=.15)
    fig.tight_layout(pad=.8)
    fig.savefig(path, dpi=180, facecolor='white')
    plt.close(fig)

def main():
    names = ['summary','delivery_preferences','target_preferences','spatial_preferences','outcomes','combined_routines']
    data = {n: pd.read_csv(OUT / f'team_{n}.csv') for n in names}
    pdfdir = OUT / 'dossiers'; pdfdir.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='Small', fontName='Helvetica', fontSize=9, leading=12, textColor=colors.HexColor(NAVY)))
    styles.add(ParagraphStyle(name='Note', fontName='Helvetica', fontSize=8, leading=10, textColor=colors.HexColor('#52636A')))
    styles.add(ParagraphStyle(name='HeadingCustom', fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=colors.HexColor(NAVY), spaceAfter=4))
    for r in data['summary'].itertuples(index=False):
        team, comp = r.team, r.competition
        slug = f'{team}_{comp}'.lower().replace(' ', '_')
        folder = OUT / 'visualizations' / slug; folder.mkdir(parents=True, exist_ok=True)
        d,t,s,o,c = [subset(data[n],team,comp) for n in names[1:]]
        for df,n in [(d,r.total_corners),(t,r.total_corners),(s,r.spatial_corners)]:
            assert df['count'].sum() == n, f'Count mismatch: {team}'
        assert c.n.sum() == r.spatial_corners
        o = o[o['sample']=='all_pass_corners'].set_index('outcome')
        assert len(o)==3 and (o.n==r.total_corners).all()
        assert o.loc['shot','count']==r.shots and o.loc['any_goal','count']==r.goals
        for df,col,title,file in [(d,'delivery_type',f'Delivery mix (n={r.total_corners})','delivery'),(t,'target_zone',f'Target zones (n={r.total_corners})','targets'),(s,'cluster_name',f'Spatial groups (n={r.spatial_corners})','spatial')]:
            chart(df,col,title,folder/f'{file}.png')
        def p(txt, style='Small'): return Paragraph(txt,styles[style])
        story = [p('SET-PIECE MINING / TOURNAMENT PROFILE','Note'),p(f'<font size="23"><b>{escape(team)}</b></font>','Title'),p(f'{escape(comp)} | {r.matches_with_corners} matches with corners'),p('Full tournament, including the final; retrospective profile.' if team in ('Argentina', 'France') and comp == 'World Cup 2022' else 'Full tournament; retrospective profile.','Note'),Spacer(1,9)]
        metrics = Table([[p(f'<b>{r.total_corners}</b><br/>Pass-type corners'),p(f'<b>{r.spatial_corners}</b><br/>Spatial corners'),p(f'<b>{r.spatial_coverage_pct:.1f}%</b><br/>Spatial coverage'),p(f'<b>{r.mean_xg_per_corner:.3f}</b><br/>Mean xG / corner')]],colWidths=[130]*4)
        metrics.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#E8F1F0')),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)])); story += [metrics,Spacer(1,6)]
        story += [Table([[Image(str(folder/'delivery.png'),width=260,height=135),Image(str(folder/'targets.png'),width=260,height=135)]],colWidths=[260,260])]
        top = c[c.n==c.n.max()]
        routines = '; '.join(f"{x.cluster_name} + {x.delivery_type}: {x.n} corners, {x.shots} with shots" for x in top.itertuples())
        story += [Table([[Image(str(folder/'spatial.png'),width=260,height=135),[p('Most frequent spatial routine(s)','HeadingCustom'),p(escape(routines)),Spacer(1,6),p('Groups approximate a median split of the positioning continuum; frequency is not effectiveness.','Note')]]],colWidths=[260,260],style=[('VALIGN',(0,0),(-1,-1),'MIDDLE')]),Spacer(1,5),p('Outcome frequencies | all pass-type corners','HeadingCustom')]
        rows=[['Outcome','Count / n','Rate','95% Wilson CI']]
        for key,name in [('shot','Shot'),('any_goal','Goal (incl. own goal)'),('second_phase_shot','Second-phase shot')]:
            x=o.loc[key]; rows.append([name,f"{int(x['count'])}/{int(x.n)}",f'{x.rate:.1%}',f'{x.ci_lower:.1%} - {x.ci_upper:.1%}'])
        table=Table(rows,colWidths=[180,95,85,160]); table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor(NAVY)),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#F0F5F4'),colors.white]),('BOTTOMPADDING',(0,0),(-1,-1),5)])); story += [table,Spacer(1,9)]
        story += [p('Descriptive observations and preparation','HeadingCustom'),p(escape(f"Most frequent delivery: {leaders(d,'delivery_type')}. Leading target: {leaders(t,'target_zone')}. Leading spatial group: {leaders(s,'cluster_name')}.")),Spacer(1,4),p(escape(f"Review the leading delivery and target patterns in video; prepare for variation along the positioning continuum and second-phase situations ({int(o.loc['second_phase_shot','count'])} observed).")),Spacer(1,8),p('Limitations: Spatial coverage is incomplete; short corners mainly lack freeze frames. Small samples and Wilson intervals ignoring within-match dependence limit inference. Target zones describe recorded delivery endpoints, not necessarily intended targets. Descriptive findings only.','Note')]
        path=pdfdir/f'{slug}.pdf'
        SimpleDocTemplate(str(path),pagesize=A4,leftMargin=35,rightMargin=35,topMargin=28,bottomMargin=28).build(story)
        print(f'Saved: {path}')

if __name__=='__main__': main()