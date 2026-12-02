"""Check saved review provenance and quotes, then summarize assistant ratings."""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from citation_guard import check_citations
from eval_retrieval import fingerprint
from multidoc_lab import format_excerpts


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(review, report):
    require(review['schema_version'] == 1 and review['rubric_version'] == '1.0',
            'Unsupported review schema or rubric')
    require(review['source_report_digest_format'] == 'canonical_json_fingerprint_v1' and
            fingerprint(report) == review['source_report_sha256'], 'Source report digest mismatch')
    rows = report['records']
    ratings = review['records']
    ids = [row['id'] for row in rows]
    rated_ids = [row['record_id'] for row in ratings]
    require(len(ids) == len(set(ids)) and len(rated_ids) == len(set(rated_ids)),
            'Duplicate record IDs')
    require(set(ids) == set(rated_ids), 'Review must cover every source record')
    saved = {row['id']: row for row in rows}
    assertions = []
    attempts = 0
    for rating in ratings:
        row = saved[rating['record_id']]
        case = row['case']
        answer = row['guard']['answer']
        require(fingerprint(answer) == rating['answer_sha256'], 'Answer digest mismatch')
        require(fingerprint(format_excerpts(case['excerpts'])) ==
                row['context_sha256'] == rating['context_sha256'], 'Context digest mismatch')
        require(rating['expected_disposition'] == case['expected_disposition'],
                'Expected disposition mismatch')
        require(rating['observed_disposition'] == row['review']['disposition'] and
                rating['citation_support'] == row['review']['citation_support'],
                'Rating disagrees with original source review')
        require(type(rating['expected_claims_complete']) is bool, 'Missing completeness rating')
        require(rating['gap_or_conflict_appropriate'] in (True, False, None), 'Invalid gap rating')
        require(rating['assertions'], 'Missing assertion review')
        for assertion in rating['assertions']:
            require(assertion['answer_quote'] in answer, 'Answer quote mismatch')
            require(assertion['kind'] in {'document_claim', 'context_gap'}, 'Invalid assertion kind')
            require(assertion['support'] in {'supported', 'misattributed', 'unsupported'},
                    'Invalid support rating')
            require(bool(assertion['rationale']), 'Missing support rationale')
            labels = assertion['labels']
            require(labels and all(type(n) is int and 1 <= n <= len(case['excerpts'])
                                   for n in labels), 'Invalid assertion label')
            require(set(labels) == {e['label'] for e in assertion['evidence']},
                    'Evidence labels mismatch')
            for evidence in assertion['evidence']:
                require(bool(evidence['quote']) and evidence['quote'] in
                        case['excerpts'][evidence['label'] - 1]['text'], 'Evidence quote mismatch')
            assertions.append(assertion)
        has_support_failure = any(a['support'] != 'supported' for a in rating['assertions'])
        require((rating['citation_support'] == 'fail') == has_support_failure,
                'Answer support rating disagrees with assertion ratings')
        for attempt in row['guard']['attempts']:
            require(check_citations(attempt['draft'], len(case['excerpts'])) == attempt['check'],
                    'Saved numeric decision mismatch')
            attempts += 1
    gap_ratings = [r['gap_or_conflict_appropriate'] for r in ratings
                   if r['gap_or_conflict_appropriate'] is not None]
    return {
        'status': 'passed',
        'scope': 'Review provenance, exact quote checks, numeric replay and rating aggregation. Semantic judgments require source review.',
        'records_checked': len(rows),
        'numeric_attempts_replayed': attempts,
        'displayed_numeric_valid': sum(check_citations(r['guard']['answer'], len(r['case']['excerpts']))['valid'] for r in rows),
        'expected_disposition_matches': sum(r['observed_disposition'] == r['expected_disposition'] for r in ratings),
        'expected_claims_complete': sum(r['expected_claims_complete'] for r in ratings),
        'citation_support_pass': sum(r['citation_support'] == 'pass' for r in ratings),
        'gap_or_conflict_appropriate': sum(gap_ratings),
        'gap_or_conflict_cases': len(gap_ratings),
        'assertions_checked': len(assertions),
        'assertions_supported': sum(a['support'] == 'supported' for a in assertions),
        'assertions_misattributed': sum(a['support'] == 'misattributed' for a in assertions),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('review', nargs='?', type=Path,
                        default=ROOT / 'verification/answer-support-20261201.json')
    args = parser.parse_args()
    review = json.loads(args.review.read_text(encoding='utf-8'))
    source = ROOT / review['source_report']
    print(json.dumps(audit(review, json.loads(source.read_text(encoding='utf-8'))), indent=2))


if __name__ == '__main__':
    main()
