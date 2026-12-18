import numpy as np
from spikeutil.core import spikes_as_df
from spikeutil.core import inst_firing_rate
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def raster_trace(analyzer):
    sorting = analyzer.sorting
    spikes = spikes_as_df(sorting)
    x_pos = analyzer.get_extension('unit_locations').data['unit_locations'][:,0]
    order = np.argsort(x_pos)
    y = np.array([order[i] for i in spikes["unit_index"]])
    trace = go.Scattergl(
        x=spikes["time"],
        y=y,
        mode="markers",
        marker=dict(size=2, color='black'),
        name='spikes'
    )
    return trace

def firing_rate_trace(analyzer):
    sorting = analyzer.sorting
    fr, sfreq = inst_firing_rate(sorting)
    t = np.linspace(0, len(fr)/sfreq, len(fr))
    trace = go.Scattergl(x=t,y=fr,name='firing rate')
    return trace

def activity_figure(analyzer, labels, window=60):
    analyzer = analyzer.select_units(analyzer.unit_ids[labels=='good'])
    sorting = analyzer.sorting

    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True, shared_yaxes=False,
        vertical_spacing=0.02
    )
    
    fig.add_trace(firing_rate_trace(analyzer), row=1, col=1)
    fig.add_trace(raster_trace(analyzer), row=2, col=1)

    fig.update_xaxes(
        range=[0,window],
        title='Time (s)',
        row=2,
    )
    fig.update_yaxes(
        row=1,
        fixedrange=True,
        title = 'Unit firing rate (Hz)'
    )
    fig.update_yaxes(
        row=2,
        fixedrange=True,
        range=[len(sorting.unit_ids),0],
        title='Unit'
    )
    return fig
