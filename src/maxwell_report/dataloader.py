import os
import spikeinterface.core as si
import pandas as pd

def load_analyzer(root):
    analyzer_path = os.path.join(root, 'analyzer')
    analyzer = si.load_sorting_analyzer(
       analyzer_path,
    )
    analyzer.get_extension('unit_locations')

    labels_path = os.path.join(root, 'labels.csv')
    df_labels = pd.read_csv(labels_path)
    labels = df_labels['bombcell_label'].to_numpy()

    return analyzer, labels
