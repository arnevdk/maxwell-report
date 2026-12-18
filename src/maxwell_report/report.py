import report_creator as rc
from maxwell_report.dataloader import load_analyzer
from maxwell_report.figures.chip import chip_figure
from maxwell_report.figures.units import units_figure
from maxwell_report.rigor import check_rigor
from maxwell_report.figures.activity import activity_figure

EXTRA_CSS = """
.letter-icon {display: none !important;}
h1 {font-size: 24pt !important;}    
block-component {padding: 0 !important;}
"""

                       
def create_report(root, out):
    analyzer, labels = load_analyzer(root)

    with rc.ReportCreator(
            title=root,
            flat_look=True,
    ) as report:
        view = rc.Block(
            rc.Html("", css=EXTRA_CSS),
            *_info_block(analyzer, labels),
            *_rigor_block(analyzer, labels),
            *_units_block(analyzer, labels),
            *_activity_block(analyzer, labels),
        )
        report.save(view, out)

def section(text):
    return [
        rc.Separator(label=text)
    ]

def _info_block(analyzer, labels):
    sorting = analyzer.sorting
    duration = sorting.get_end_time() - sorting.get_start_time()
    analyzer_good = analyzer.select_units(analyzer.unit_ids[labels=='good'])
    return [
    rc.Markdown(f"""
        **Duration:** {duration/60} min \\
        **Channels:** {len(analyzer.channel_ids)} channels \\
        **Good units:** {len(analyzer_good.unit_ids)}/{len(analyzer.unit_ids)} good units 
    """)
    ]


def _rigor_block(analyzer, labels):
    rigor = check_rigor(analyzer, labels)
    passed = min([r['pass'] for r in rigor if 'pass' in r])
    for r in rigor:
        if'pass' in r:
            r['pass'] = '✅' if r['pass'] else '❌'
    output = [*section("RIGOR")]
    if not passed:
        output.append(rc.Warning(
            "This recording did not pass the RIGOR criteria"
        ))
    output.append(rc.Table(rigor))

    return output

def _units_block(analyzer, labels):
    metrics_df = analyzer.get_metrics_extension_data()
    metrics_df = metrics_df.reset_index(names='unit_id')
    metrics_df.insert(1, 'quality', labels)
    return [
        *section("Units"),
        rc.Group(
            rc.Widget(chip_figure(analyzer, labels)),
            rc.Widget(units_figure(analyzer, labels))
        ),
        rc.Collapse(
            rc.DataTable(metrics_df),
            label='Metrics'
        )
    ]

def _activity_block(analyzer, labels):
    n_spikes = analyzer.sorting.count_total_num_spikes()
    duration = analyzer.sorting.get_end_time()
    n_units = len(analyzer.unit_ids)
    firing_rate = n_spikes/(duration*n_units)
    return [
        *section('Activity'),
        rc.Markdown(f"""
        **Overall unit firing rate:** {firing_rate} (Hz) \\
        """),
        rc.Widget(activity_figure(analyzer, labels)),
    ]
