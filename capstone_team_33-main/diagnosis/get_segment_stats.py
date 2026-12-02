import sys
import numpy as np

sys.path.insert(0, '/Users/prekshakreddy/Desktop/capstone_team_33')
from evaluation.eval_utils import load_all_test_metadata, load_contract_text, segment_contract_text

def main():
    test_data = load_all_test_metadata()
    all_lengths = []
    segments_per_contract = []
    
    for contract_id, metadata in test_data:
        raw_text = load_contract_text(contract_id)
        segments = segment_contract_text(raw_text)
        
        segments_per_contract.append(len(segments))
        for s in segments:
            all_lengths.append(len(s))
            
    print(f"Total contracts: {len(test_data)}")
    print(f"Total segments: {len(all_lengths)}")
    print(f"Average segments per contract: {np.mean(segments_per_contract):.1f}")
    print(f"Median segments per contract: {np.median(segments_per_contract):.1f}")
    print(f"Min segments per contract: {np.min(segments_per_contract)}")
    print(f"Max segments per contract: {np.max(segments_per_contract)}")
    print(f"Average segment length: {np.mean(all_lengths):.1f}")
    print(f"Median segment length: {np.median(all_lengths):.1f}")
    print(f"Min segment length: {np.min(all_lengths)}")
    print(f"Max segment length: {np.max(all_lengths)}")

if __name__ == '__main__':
    main()
