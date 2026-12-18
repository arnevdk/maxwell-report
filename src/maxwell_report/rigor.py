import numpy as np

AMPLITUDE_THRESH = 50
AMPLITUDE_CUTOFF_THRESH = 0.2
YIELD_PASS = 0.1
RP_VIOLATIONS_THRESH = 0.1

def check_rigor(analyzer, labels):
    rigor = []

    # Yield > 0.1
    yield_ =  len(labels[labels=='good'])/len(labels)
    rigor.append({
        'criterion': 'yield',
        'value':yield_,
        'threshold': YIELD_PASS,
        'pass': yield_ > YIELD_PASS,
        })
    
    analyzer_good = analyzer.select_units(analyzer.unit_ids[labels=='good'])
    df_metrics = analyzer_good.get_metrics_extension_data()
    
    # Median amplitude
    amplitudes = df_metrics['amplitude_median'].abs()
    amplitudes_pass = amplitudes>AMPLITUDE_THRESH
    n_amplitudes_pass = np.count_nonzero(amplitudes_pass)
    rigor.append({
        'criterion': 'median_amplitude',
        'value': f'{n_amplitudes_pass}/{len(amplitudes)} units',
        'threshold': AMPLITUDE_THRESH,
        'pass': np.all(amplitudes_pass)
    })


    # RP violations
    rp_violations = df_metrics['rp_violations']
    rp_violations_pass = rp_violations>RP_VIOLATIONS_THRESH
    n_rp_violations_pass = np.count_nonzero(rp_violations_pass)
    rigor.append({
        'criterion': 'rp_violations',
        'value': f'{n_rp_violations_pass}/{len(rp_violations)} units',
        'threshold': RP_VIOLATIONS_THRESH,
        'pass': np.all(rp_violations_pass)
        })

    amplitude_cutoff = df_metrics['amplitude_cutoff']
    amplitude_cutoff_pass = amplitude_cutoff<AMPLITUDE_CUTOFF_THRESH
    n_amplitude_cutoff_pass = np.count_nonzero(amplitude_cutoff_pass)
    rigor.append({
        'criterion': 'amplitude_cutoff',
        'value': f'{n_amplitude_cutoff_pass}/{len(amplitude_cutoff)} units',
        'threshold': AMPLITUDE_CUTOFF_THRESH,
        'pass': np.all(amplitude_cutoff_pass)
    })
    
    rigor.append({'criterion':'noise_level'})
    rigor.append({'criterion':'lfp_derivative'})
    rigor.append({'criterion':'noisy_channels'})
    rigor.append({'criterion':'artefacts'})
 
    return rigor


