import plotly.graph_objects as go
from maxwell_report.chip import CHIP_WIDTH_uM, CHIP_HEIGHT_uM
import numpy as np

QUALITY_CMAP = {
    'good': 'green',
    'mua': 'red',
    'non_soma': 'magenta',
    'noise': 'gray',
}

def chip_figure(analyzer, labels):
    fig = go.Figure()
    fig.add_trace(get_chan_pos_trace(analyzer))
    for label in np.unique(labels):
        analyzer_label = analyzer.select_units(analyzer.unit_ids[labels == label])
        unit_pos = analyzer_label.get_extension('unit_locations').data['unit_locations']
        fig.add_trace(get_unit_pos_trace(analyzer_label, label))
    
    fig.update_xaxes(
        title='X pos. (μm)',
        range=[0,CHIP_WIDTH_uM],
        constrain="domain",
    )
    fig.update_yaxes(
        title='Y pos. (μm)',
        scaleanchor="x",
        scaleratio=1,
        range=[0,CHIP_HEIGHT_uM],
        constrain="domain",
    )
    fig.update_layout(width=CHIP_WIDTH_uM/4, height=CHIP_HEIGHT_uM/4)
    return fig

def get_chan_pos_trace(analyzer):
    chan_pos = analyzer.get_probe().contact_positions
    trace = go.Scatter(
        x=chan_pos[:,0],
        y=chan_pos[:,1],
        mode='markers',
        marker=dict(
            size=3,
            color="white",
            line=dict(color='black', width=1)
        ),
        name = 'Channels'
    )
    return trace

def get_unit_pos_trace(analyzer, label):
    unit_pos = analyzer.get_extension('unit_locations').data['unit_locations']
    trace = go.Scatter(
        x = unit_pos[:,0],
        y=unit_pos[:,1],
        hovertext=[f'Unit {i} ({label})' for i in analyzer.unit_ids],
        mode='markers',
        name = f'{label} units',
        marker = dict(
            size =4,
            color = QUALITY_CMAP[label]
        )
    )
    return trace


