import spikeinterface.widgets as sw

def units_figure(analyzer, labels):
    res = sw.plot_unit_labels(analyzer, labels)
    return res.figure
