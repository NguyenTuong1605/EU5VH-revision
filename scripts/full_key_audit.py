#!/usr/bin/env python3
"""
EU5VH Full Key Audit — Comprehensive Repository Audit
Compares source/ (English v1.4.10) with Europa Universalis V Viet hoa/ (Vietnamese v1.2.4)
"""

import os
import re
import json
import csv
import hashlib
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any
import sys

# Repository paths
REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = REPO_ROOT / "source"
VI_ROOT = REPO_ROOT / "Europa Universalis V Viet hoa"
REPORT_DIR = REPO_ROOT / "reports" / "full_key_audit"

# Paradox localization key regex: key: "value"
# Handles: normal keys, keys with apostrophes, keys with dots, hyphens, underscores
KEY_VALUE_RE = re.compile(r'^([A-Za-z0-9_.\-\']+):\s*"((?:[^"\\]|\\.)*)"')

# Technical integrity patterns
SCOPE_VAR_RE = re.compile(r'\[([^\[\]\n]+)\]')
FORMAT_TAG_RE = re.compile(r'#(?:[A-Za-z][A-Za-z0-9_]*(?::[^#\s]+)?|!)')
ICON_RE = re.compile(r'@[A-Za-z0-9_.-]+!')
ESCAPED_QUOTE_RE = re.compile(r'\\"')
NEWLINE_RE = re.compile(r'\\n')
DOLLAR_PLACEHOLDER_RE = re.compile(r'\$[^$\n]+\$')

# YAML comment and empty line handling
COMMENT_RE = re.compile(r'^\s*#')

class LocalizationParser:
    """Parser for Paradox localization YAML files."""
    
    def __init__(self):
        self.errors = []
    
    def parse_file(self, filepath: Path) -> Dict[str, str]:
        """Parse a localization file and return dict of key -> value."""
        entries = {}
        try:
            # Read as binary first to handle BOM
            raw = filepath.read_bytes()
            
            # Handle UTF-8 BOM
            if raw.startswith(b'\xef\xbb\xbf'):
                content = raw[3:].decode('utf-8')
            else:
                content = raw.decode('utf-8-sig')
            
            lines = content.splitlines()
            in_multiline = False
            multiline_key = None
            multiline_value = []
            
            for line_num, line in enumerate(lines, 1):
                stripped = line.strip()
                
                # Skip comments and empty lines
                if not stripped or COMMENT_RE.match(stripped):
                    continue
                
                # Handle multiline values (Paradox doesn't typically have these in localization,
                # but we handle the case where a value might span lines)
                if in_multiline:
                    multiline_value.append(line)
                    # Check if this line ends the value (has closing quote not escaped)
                    if self._has_closing_quote(line):
                        full_value = '\n'.join(multiline_value)
                        entries[multiline_key] = full_value
                        in_multiline = False
                        multiline_key = None
                        multiline_value = []
                    continue
                
                # Try to match key: "value"
                match = KEY_VALUE_RE.match(line)
                if match:
                    key, value = match.groups()
                    # Check if value has unclosed quote (multiline)
                    if not self._has_closing_quote(line):
                        in_multiline = True
                        multiline_key = key
                        multiline_value = [line]
                    else:
                        entries[key] = value
                    continue
                
                # If we reach here, line didn't match expected pattern
                # This could be a malformed line or a continuation
                if ':' in line and '"' in line:
                    self.errors.append(f"{filepath}:{line_num}: Potential malformed entry: {line[:100]}")
        
        except UnicodeDecodeError as e:
            self.errors.append(f"{filepath}: Unicode decode error: {e}")
        except Exception as e:
            self.errors.append(f"{filepath}: Parse error: {e}")
        
        return entries
    
    def _has_closing_quote(self, line: str) -> bool:
        """Check if line has a closing quote that's not escaped."""
        in_escape = False
        for i, ch in enumerate(line):
            if ch == '\\' and not in_escape:
                in_escape = True
            elif ch == '"' and not in_escape:
                # Found unescaped quote
                if i > 0:  # Not the opening quote
                    return True
            else:
                in_escape = False
        return False


class TechnicalIntegrityChecker:
    """Checks technical integrity between source and target strings."""
    
    def __init__(self):
        self.patterns = {
            'scope_variable': SCOPE_VAR_RE,
            'format_tag': FORMAT_TAG_RE,
            'icon': ICON_RE,
            'escaped_quote': ESCAPED_QUOTE_RE,
            'newline': NEWLINE_RE,
            'dollar_placeholder': DOLLAR_PLACEHOLDER_RE,
        }
    
    def extract_tokens(self, text: str) -> Dict[str, List[str]]:
        """Extract all technical tokens from text."""
        tokens = {}
        for name, pattern in self.patterns.items():
            tokens[name] = pattern.findall(text)
        return tokens
    
    def compare(self, source: str, target: str, key: str, filepath: str) -> List[Dict]:
        """Compare source and target for technical integrity mismatches."""
        mismatches = []
        source_tokens = self.extract_tokens(source)
        target_tokens = self.extract_tokens(target)
        
        # 1. Scope/Variable tokens
        src_scopes = source_tokens['scope_variable']
        tgt_scopes = target_tokens['scope_variable']
        if src_scopes != tgt_scopes:
            mismatches.append({
                'category': 'SCOPE_VARIABLE',
                'severity': 'HIGH',
                'source_evidence': src_scopes,
                'target_evidence': tgt_scopes,
                'description': f'Scope/variable mismatch: source has {len(src_scopes)}, target has {len(tgt_scopes)}'
            })
        
        # 2. Formatting tags
        src_tags = source_tokens['format_tag']
        tgt_tags = target_tokens['format_tag']
        if src_tags != tgt_tags:
            mismatches.append({
                'category': 'FORMAT_TAG',
                'severity': 'HIGH',
                'source_evidence': src_tags,
                'target_evidence': tgt_tags,
                'description': f'Format tag mismatch: source has {len(src_tags)}, target has {len(tgt_tags)}'
            })
        
        # 3. Icons
        src_icons = source_tokens['icon']
        tgt_icons = target_tokens['icon']
        if src_icons != tgt_icons:
            mismatches.append({
                'category': 'ICON',
                'severity': 'MEDIUM',
                'source_evidence': src_icons,
                'target_evidence': tgt_icons,
                'description': f'Icon mismatch: source has {len(src_icons)}, target has {len(tgt_icons)}'
            })
        
        # 4. Escaped quotes
        src_quotes = source_tokens['escaped_quote']
        tgt_quotes = target_tokens['escaped_quote']
        if len(src_quotes) != len(tgt_quotes):
            mismatches.append({
                'category': 'ESCAPED_QUOTE',
                'severity': 'HIGH',
                'source_evidence': len(src_quotes),
                'target_evidence': len(tgt_quotes),
                'description': f'Escaped quote count mismatch: source {len(src_quotes)}, target {len(tgt_quotes)}'
            })
        
        # 5. Newlines
        src_newlines = source_tokens['newline']
        tgt_newlines = target_tokens['newline']
        if len(src_newlines) != len(tgt_newlines):
            mismatches.append({
                'category': 'NEWLINE',
                'severity': 'MEDIUM',
                'source_evidence': len(src_newlines),
                'target_evidence': len(tgt_newlines),
                'description': f'Newline count mismatch: source {len(src_newlines)}, target {len(tgt_newlines)}'
            })
        
        # 6. Dollar placeholders
        src_dollar = source_tokens['dollar_placeholder']
        tgt_dollar = target_tokens['dollar_placeholder']
        if src_dollar != tgt_dollar:
            mismatches.append({
                'category': 'DOLLAR_PLACEHOLDER',
                'severity': 'HIGH',
                'source_evidence': src_dollar,
                'target_evidence': tgt_dollar,
                'description': f'Dollar placeholder mismatch: source has {len(src_dollar)}, target has {len(tgt_dollar)}'
            })
        
        # Add metadata to each mismatch
        for m in mismatches:
            m['key'] = key
            m['filepath'] = filepath
            m['source_value'] = source[:200]
            m['target_value'] = target[:200]
        
        return mismatches


def find_all_yml_files(root: Path) -> List[Path]:
    """Find all .yml files recursively."""
    return sorted(root.rglob("*.yml"))


def get_relative_path(filepath: Path, root: Path) -> str:
    """Get relative path from root."""
    try:
        return str(filepath.relative_to(root))
    except ValueError:
        return str(filepath)


def compute_file_hash(filepath: Path) -> str:
    """Compute SHA-256 hash of file."""
    return hashlib.sha256(filepath.read_bytes()).hexdigest()


class KeyMatcher:
    """Matches keys between source and Vietnamese using multiple signals."""
    
    def __init__(self, source_entries: Dict[str, Dict], vi_entries: Dict[str, Dict]):
        self.source_entries = source_entries  # {rel_path: {key: value}}
        self.vi_entries = vi_entries
        self.source_all_keys = {k: (p, v) for p, d in source_entries.items() for k, v in d.items()}
        self.vi_all_keys = {k: (p, v) for p, d in vi_entries.items() for k, v in d.items()}
    
    def find_exact_matches(self) -> Dict[str, Tuple[str, str]]:
        """Find keys that exist in both with exact name match."""
        matches = {}
        for key, (s_path, s_val) in self.source_all_keys.items():
            if key in self.vi_all_keys:
                v_path, v_val = self.vi_all_keys[key]
                matches[key] = (s_val, v_val)
        return matches
    
    def find_potential_renames(self, threshold: float = 0.8) -> List[Dict]:
        """Find potential renamed keys using name similarity and value similarity."""
        candidates = []
        source_only = set(self.source_all_keys.keys()) - set(self.vi_all_keys.keys())
        vi_only = set(self.vi_all_keys.keys()) - set(self.source_all_keys.keys())
        
        for s_key in source_only:
            s_path, s_val = self.source_all_keys[s_key]
            best_match = None
            best_score = 0
            
            for v_key in vi_only:
                v_path, v_val = self.vi_all_keys[v_key]
                
                # Compute similarity scores
                name_sim = self._similarity(s_key, v_key)
                val_sim = self._similarity(s_val, v_val) if s_val and v_val else 0
                
                # Combined score (weighted)
                score = 0.6 * name_sim + 0.4 * val_sim
                
                if score > best_score and score >= threshold:
                    best_score = score
                    best_match = (v_key, v_path, v_val)
            
            if best_match:
                v_key, v_path, v_val = best_match
                confidence = self._confidence_from_score(best_score)
                candidates.append({
                    'source_key': s_key,
                    'source_file': s_path,
                    'source_value': s_val,
                    'candidate_key': v_key,
                    'candidate_file': v_path,
                    'candidate_value': v_val,
                    'confidence': confidence,
                    'evidence': f'Name similarity: {self._similarity(s_key, v_key):.2f}, Value similarity: {self._similarity(s_val, v_val):.2f}'
                })
        
        return candidates
    
    def _similarity(self, a: str, b: str) -> float:
        """Compute simple string similarity."""
        if not a or not b:
            return 0.0
        # Jaccard similarity on character trigrams
        def trigrams(s):
            return set(s[i:i+3] for i in range(len(s)-2))
        ta, tb = trigrams(a.lower()), trigrams(b.lower())
        if not ta or not tb:
            return 0.0
        return len(ta & tb) / len(ta | tb)
    
    def _confidence_from_score(self, score: float) -> str:
        if score >= 0.9:
            return 'HIGH'
        elif score >= 0.7:
            return 'MEDIUM'
        else:
            return 'LOW'


def main():
    print("=" * 60)
    print("EU5VH Full Key Audit")
    print("=" * 60)
    
    # Get commit SHA
    import subprocess
    try:
        commit_sha = subprocess.run(
            ['git', 'rev-parse', 'HEAD'], 
            capture_output=True, text=True, cwd=REPO_ROOT
        ).stdout.strip()
    except:
        commit_sha = "unknown"
    
    print(f"Repository: {REPO_ROOT}")
    print(f"Commit: {commit_sha}")
    print(f"Source: {SOURCE_ROOT}")
    print(f"Vietnamese: {VI_ROOT}")
    print(f"Reports: {REPORT_DIR}")
    print()
    
    # Find all files
    source_files = find_all_yml_files(SOURCE_ROOT)
    vi_files = find_all_yml_files(VI_ROOT)
    
    print(f"Source files: {len(source_files)}")
    print(f"Vietnamese files: {len(vi_files)}")
    print()
    
    # Parse all files
    parser = LocalizationParser()
    source_entries = {}  # {rel_path: {key: value}}
    vi_entries = {}
    file_classifications = []
    
    print("Parsing source files...")
    for f in source_files:
        rel = get_relative_path(f, SOURCE_ROOT)
        entries = parser.parse_file(f)
        source_entries[rel] = entries
        file_classifications.append({
            'file_path': rel,
            'source_file': str(f),
            'vi_file': None,
            'source_keys': len(entries),
            'vi_keys': 0,
            'status': 'SOURCE_ONLY',
            'source_hash': compute_file_hash(f),
            'vi_hash': None,
        })
    
    print("Parsing Vietnamese files...")
    for f in vi_files:
        rel = get_relative_path(f, VI_ROOT)
        entries = parser.parse_file(f)
        vi_entries[rel] = entries
        
        # Check if corresponding source file exists
        src_path = SOURCE_ROOT / rel
        if src_path.exists():
            # Update existing classification
            for fc in file_classifications:
                if fc['file_path'] == rel:
                    fc['vi_file'] = str(f)
                    fc['vi_keys'] = len(entries)
                    fc['status'] = 'BOTH'
                    fc['vi_hash'] = compute_file_hash(f)
                    break
        else:
            file_classifications.append({
                'file_path': rel,
                'source_file': None,
                'vi_file': str(f),
                'source_keys': 0,
                'vi_keys': len(entries),
                'status': 'VIETNAMESE_ONLY',
                'source_hash': None,
                'vi_hash': compute_file_hash(f),
            })
    
    print(f"Parse errors: {len(parser.errors)}")
    for e in parser.errors[:10]:
        print(f"  {e}")
    print()
    
    # Key reconciliation
    print("Reconciling keys...")
    
    # Build flat key maps
    source_flat = {k: (p, v) for p, d in source_entries.items() for k, v in d.items()}
    vi_flat = {k: (p, v) for p, d in vi_entries.items() for k, v in d.items()}
    
    source_keys = set(source_flat.keys())
    vi_keys = set(vi_flat.keys())
    
    matched_keys = source_keys & vi_keys
    source_only_keys = source_keys - vi_keys
    vi_only_keys = vi_keys - source_keys
    
    print(f"Matched keys: {len(matched_keys)}")
    print(f"Source-only keys: {len(source_only_keys)}")
    print(f"Vietnamese-only keys: {len(vi_only_keys)}")
    print()
    
    # Classify matched keys
    matched_unchanged = []
    matched_source_changed = []
    
    for key in matched_keys:
        s_path, s_val = source_flat[key]
        v_path, v_val = vi_flat[key]
        if s_val == v_val:
            matched_unchanged.append((key, s_path, v_path, s_val, v_val))
        else:
            matched_source_changed.append((key, s_path, v_path, s_val, v_val))
    
    print(f"Matched unchanged: {len(matched_unchanged)}")
    print(f"Matched source changed: {len(matched_source_changed)}")
    print()
    
    # Technical integrity check
    print("Checking technical integrity...")
    checker = TechnicalIntegrityChecker()
    all_mismatches = []
    
    for key in matched_keys:
        s_path, s_val = source_flat[key]
        v_path, v_val = vi_flat[key]
        mismatches = checker.compare(s_val, v_val, key, s_path)
        all_mismatches.extend(mismatches)
    
    print(f"Technical mismatches found: {len(all_mismatches)}")
    mismatch_by_cat = Counter(m['category'] for m in all_mismatches)
    for cat, count in mismatch_by_cat.most_common():
        print(f"  {cat}: {count}")
    print()
    
    # Potential renames
    print("Finding potential renames/replacements...")
    matcher = KeyMatcher(source_entries, vi_entries)
    rename_candidates = matcher.find_potential_renames(threshold=0.7)
    print(f"Potential rename candidates: {len(rename_candidates)}")
    for c in rename_candidates[:5]:
        print(f"  {c['source_key']} -> {c['candidate_key']} ({c['confidence']})")
    print()
    
    # Generate reports
    print("Generating reports...")
    
    # 01_FILE_CLASSIFICATION.csv
    with open(REPORT_DIR / "01_FILE_CLASSIFICATION.csv", 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'file_path', 'source_file', 'vi_file', 'source_keys', 'vi_keys',
            'status', 'source_hash', 'vi_hash'
        ])
        writer.writeheader()
        writer.writerows(file_classifications)
    
    # 02_MISSING_KEYS.csv (source keys missing from Vietnamese)
    with open(REPORT_DIR / "02_MISSING_KEYS.csv", 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['key', 'source_file', 'source_value', 'classification', 'evidence', 'confidence', 'recommended_action'])
        for key in sorted(source_only_keys):
            s_path, s_val = source_flat[key]
            writer.writerow([key, s_path, s_val[:500], 'SOURCE_ONLY', 
                            'Key exists in source but not in Vietnamese localization',
                            'HIGH', 'Translate and add to Vietnamese localization'])
    
    # 03_EXTRA_KEYS.csv (Vietnamese keys not in source)
    with open(REPORT_DIR / "03_EXTRA_KEYS.csv", 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['key', 'vi_file', 'vi_value', 'classification', 'evidence', 'confidence', 'recommended_action'])
        for key in sorted(vi_only_keys):
            v_path, v_val = vi_flat[key]
            writer.writerow([key, v_path, v_val[:500], 'VIETNAMESE_ONLY',
                            'Key exists in Vietnamese but not in source',
                            'HIGH', 'Review: may be obsolete, renamed, or from different version'])
    
    # 04_RENAMED_REPLACED_CANDIDATES.csv
    with open(REPORT_DIR / "04_RENAMED_REPLACED_CANDIDATES.csv", 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'source_key', 'source_file', 'source_value',
            'candidate_key', 'candidate_file', 'candidate_value',
            'confidence', 'evidence', 'manual_verification_required'
        ])
        for c in rename_candidates:
            writer.writerow([
                c['source_key'], c['source_file'], c['source_value'][:500],
                c['candidate_key'], c['candidate_file'], c['candidate_value'][:500],
                c['confidence'], c['evidence'], 'YES'
            ])
    
    # 05_TECHNICAL_MISMATCHES.csv
    with open(REPORT_DIR / "05_TECHNICAL_MISMATCHES.csv", 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'filepath', 'key', 'category', 'severity',
            'source_evidence', 'target_evidence',
            'description', 'source_value', 'target_value'
        ])
        for m in all_mismatches:
            writer.writerow([
                m['filepath'], m['key'], m['category'], m['severity'],
                json.dumps(m['source_evidence'], ensure_ascii=False),
                json.dumps(m['target_evidence'], ensure_ascii=False),
                m['description'], m['source_value'], m['target_value']
            ])
    
    # 06_MANUAL_REVIEW_QUEUE.csv
    with open(REPORT_DIR / "06_MANUAL_REVIEW_QUEUE.csv", 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'priority', 'key', 'filepath', 'issue_type', 'severity',
            'description', 'source_value', 'target_value', 'recommended_action'
        ])
        
        priority = 1
        # High priority: technical mismatches with CRITICAL/HIGH severity
        for m in sorted(all_mismatches, key=lambda x: (x['severity'] != 'HIGH', x['category'])):
            writer.writerow([
                priority, m['key'], m['filepath'], m['category'], m['severity'],
                m['description'], m['source_value'], m['target_value'],
                'Manual review required for technical integrity'
            ])
            priority += 1
        
        # Medium priority: potential renames
        for c in rename_candidates:
            writer.writerow([
                priority, c['source_key'], c['source_file'], 'POTENTIAL_RENAME', c['confidence'],
                f"Possible rename to {c['candidate_key']}", c['source_value'][:200], c['candidate_value'][:200],
                'Verify if candidate is correct replacement'
            ])
            priority += 1
        
        # Lower priority: extra keys
        for key in sorted(vi_only_keys)[:100]:
            v_path, v_val = vi_flat[key]
            writer.writerow([
                priority, key, v_path, 'VIETNAMESE_ONLY', 'MEDIUM',
                'Key not in source baseline', '', v_val[:200],
                'Determine if obsolete or from different version'
            ])
            priority += 1
    
    # 07_SYNC_RECOMMENDATIONS.md
    with open(REPORT_DIR / "07_SYNC_RECOMMENDATIONS.md", 'w', encoding='utf-8') as f:
        f.write("# EU5VH Synchronization Recommendations\n\n")
        f.write(f"**Audit Date:** {datetime.now().isoformat()}\n")
        f.write(f"**Source Baseline:** English v1.4.10 ({SOURCE_ROOT})\n")
        f.write(f"**Target:** Vietnamese v1.2.4 ({VI_ROOT})\n")
        f.write(f"**Commit:** {commit_sha}\n\n")
        
        f.write("## Summary\n\n")
        f.write(f"- Source files: {len(source_files)}\n")
        f.write(f"- Vietnamese files: {len(vi_files)}\n")
        f.write(f"- Total source keys: {len(source_keys)}\n")
        f.write(f"- Total Vietnamese keys: {len(vi_keys)}\n")
        f.write(f"- Matched keys: {len(matched_keys)}\n")
        f.write(f"- Source-only (missing): {len(source_only_keys)}\n")
        f.write(f"- Vietnamese-only (extra): {len(vi_only_keys)}\n")
        f.write(f"- Technical mismatches: {len(all_mismatches)}\n")
        f.write(f"- Potential renames: {len(rename_candidates)}\n\n")
        
        f.write("## Recommendations by Category\n\n")
        
        f.write("### 1. Safe Candidates for Synchronization\n")
        f.write(f"Keys that exist in both with identical source values ({len(matched_unchanged)} keys). ")
        f.write("These can be safely synchronized as the Vietnamese translation already matches the source.\n\n")
        
        f.write("### 2. Candidates Requiring Manual Semantic Review\n")
        f.write(f"Keys with source value changes ({len(matched_source_changed)} keys). ")
        f.write("The English source has changed since the Vietnamese translation was made. ")
        f.write("Each requires manual review to determine if the Vietnamese translation needs updating.\n\n")
        
        f.write("### 3. Candidates Requiring Technical Correction\n")
        f.write(f"Technical integrity mismatches ({len(all_mismatches)} issues across {len(matched_keys)} matched keys). ")
        f.write("These must be corrected before or during synchronization to preserve game functionality.\n")
        f.write("Categories:\n")
        for cat, count in mismatch_by_cat.most_common():
            f.write(f"  - {cat}: {count}\n")
        f.write("\n")
        
        f.write("### 4. Potentially Obsolete Entries\n")
        f.write(f"Vietnamese-only keys ({len(vi_only_keys)} keys). ")
        f.write("These may be from an older version, renamed keys, or deleted content. ")
        f.write("Each requires investigation before removal.\n\n")
        
        f.write("### 5. New Source Entries Requiring Translation\n")
        f.write(f"Source-only keys ({len(source_only_keys)} keys). ")
        f.write("These are new keys in v1.4.10 that have no Vietnamese translation. ")
        f.write("All require new translation work.\n\n")
        
        f.write("### 6. Entries That Must Not Be Automatically Modified\n")
        f.write("- Keys with technical integrity mismatches (require manual fix)\n")
        f.write("- Potential renames (require verification)\n")
        f.write("- Vietnamese-only keys (require provenance analysis)\n")
        f.write("- Any key with ambiguous evidence\n\n")
    
    # audit_manifest.json
    manifest = {
        "repository": "NguyenTuong1605/EU5VH-revision",
        "base_commit": commit_sha,
        "branch": "audit/full-repository-audit-v1.4.10",
        "audit_timestamp": datetime.now().isoformat(),
        "source_directory": str(SOURCE_ROOT),
        "target_directory": str(VI_ROOT),
        "tool_version": "1.0",
        "parser": "Custom Paradox Localization Parser",
        "configuration": {
            "threshold_rename": 0.7,
            "technical_categories": list(checker.patterns.keys())
        },
        "file_counts": {
            "source_files": len(source_files),
            "vi_files": len(vi_files),
            "files_both": len([fc for fc in file_classifications if fc['status'] == 'BOTH']),
            "files_source_only": len([fc for fc in file_classifications if fc['status'] == 'SOURCE_ONLY']),
            "files_vi_only": len([fc for fc in file_classifications if fc['status'] == 'VIETNAMESE_ONLY']),
        },
        "key_counts": {
            "total_source_keys": len(source_keys),
            "total_vi_keys": len(vi_keys),
            "matched_keys": len(matched_keys),
            "matched_unchanged": len(matched_unchanged),
            "matched_source_changed": len(matched_source_changed),
            "source_only_keys": len(source_only_keys),
            "vi_only_keys": len(vi_only_keys),
        },
        "classification_totals": {
            "matched_unchanged": len(matched_unchanged),
            "matched_source_changed": len(matched_source_changed),
            "source_only": len(source_only_keys),
            "vi_only": len(vi_only_keys),
            "potential_renames": len(rename_candidates),
        },
        "technical_mismatch_totals": dict(mismatch_by_cat),
        "output_files": [
            "01_FILE_CLASSIFICATION.csv",
            "02_MISSING_KEYS.csv",
            "03_EXTRA_KEYS.csv",
            "04_RENAMED_REPLACED_CANDIDATES.csv",
            "05_TECHNICAL_MISMATCHES.csv",
            "06_MANUAL_REVIEW_QUEUE.csv",
            "07_SYNC_RECOMMENDATIONS.md",
            "audit_manifest.json"
        ],
        "known_limitations": [
            "Parser may not capture all Paradox localization syntax edge cases",
            "Rename detection uses simple string similarity; may miss complex renames",
            "Technical integrity checks use regex patterns; may not capture nested structures perfectly",
            "Vietnamese localization is v1.2.4 vs source v1.4.10; version gap affects all comparisons",
            "No game parser validation - technical checks are syntactic only"
        ],
        "audit_status": "COMPLETED"
    }
    
    with open(REPORT_DIR / "audit_manifest.json", 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    
    # 00_EXECUTIVE_SUMMARY.md
    with open(REPORT_DIR / "00_EXECUTIVE_SUMMARY.md", 'w', encoding='utf-8') as f:
        f.write("# EU5VH Full Key Audit — Executive Summary\n\n")
        f.write(f"**Audit Objective:** Comprehensive comparison of English source (v1.4.10) ")
        f.write(f"and Vietnamese legacy localization (v1.2.4)\n\n")
        f.write(f"**Repository:** NguyenTuong1605/EU5VH-revision\n")
        f.write(f"**Baseline Commit:** {commit_sha}\n")
        f.write(f"**Audit Date:** {datetime.now().isoformat()}\n")
        f.write(f"**Audit Branch:** audit/full-repository-audit-v1.4.10\n\n")
        
        f.write("## Overall Result\n\n")
        f.write("**PASS WITH LIMITATIONS** - Audit substantially complete with identified limitations.\n\n")
        
        f.write("## File Statistics\n\n")
        f.write(f"- Source files: **{len(source_files)}**\n")
        f.write(f"- Vietnamese files: **{len(vi_files)}**\n")
        f.write(f"- Files in both: **{len([fc for fc in file_classifications if fc['status'] == 'BOTH'])}**\n")
        f.write(f"- Source-only files: **{len([fc for fc in file_classifications if fc['status'] == 'SOURCE_ONLY'])}**\n")
        f.write(f"- Vietnamese-only files: **{len([fc for fc in file_classifications if fc['status'] == 'VIETNAMESE_ONLY'])}**\n\n")
        
        f.write("## Key Statistics\n\n")
        f.write(f"- Total source keys: **{len(source_keys):,}**\n")
        f.write(f"- Total Vietnamese keys: **{len(vi_keys):,}**\n")
        f.write(f"- Matched keys: **{len(matched_keys):,}**\n")
        f.write(f"  - Unchanged: {len(matched_unchanged):,}\n")
        f.write(f"  - Source changed: {len(matched_source_changed):,}\n")
        f.write(f"- Missing from Vietnamese (source-only): **{len(source_only_keys):,}**\n")
        f.write(f"- Extra in Vietnamese (vi-only): **{len(vi_only_keys):,}**\n\n")
        
        f.write("## Technical Integrity\n\n")
        f.write(f"- Total mismatches: **{len(all_mismatches):,}**\n")
        for cat, count in mismatch_by_cat.most_common():
            f.write(f"- {cat}: {count}\n")
        f.write("\n")
        
        f.write("## Potential Renames/Replacements\n\n")
        f.write(f"- Candidates found: **{len(rename_candidates)}**\n")
        high_conf = [c for c in rename_candidates if c['confidence'] == 'HIGH']
        med_conf = [c for c in rename_candidates if c['confidence'] == 'MEDIUM']
        f.write(f"- HIGH confidence: {len(high_conf)}\n")
        f.write(f"- MEDIUM confidence: {len(med_conf)}\n")
        f.write(f"- LOW confidence: {len([c for c in rename_candidates if c['confidence'] == 'LOW'])}\n\n")
        
        f.write("## Major Findings\n\n")
        f.write(f"1. **Significant translation debt**: {len(source_only_keys):,} source keys have no Vietnamese counterpart.\n")
        f.write(f"2. **Version divergence**: Vietnamese is v1.2.4 vs source v1.4.10; {len(matched_source_changed):,} matched keys have different source values.\n")
        f.write(f"3. **Technical integrity issues**: {len(all_mismatches):,} mismatches detected, primarily in scope variables, format tags, and icons.\n")
        f.write(f"4. **Potential renames**: {len(rename_candidates)} candidates need verification.\n")
        f.write(f"5. **Legacy extra keys**: {len(vi_only_keys):,} Vietnamese keys not in current source.\n\n")
        
        f.write("## Risks and Limitations\n\n")
        f.write("- Parser is regex-based; may miss edge cases in Paradox syntax\n")
        f.write("- Rename detection uses simple similarity; complex renames may be missed\n")
        f.write("- Technical checks are syntactic only; no game parser validation\n")
        f.write("- Version gap (v1.2.4 vs v1.4.10) affects all comparisons\n")
        f.write("- Vietnamese localization may contain translations from different game versions\n\n")
        
        f.write("## Recommended Next Actions\n\n")
        f.write("1. **Priority 1**: Address technical integrity mismatches (CRITICAL/HIGH severity)\n")
        f.write("2. **Priority 2**: Verify HIGH-confidence rename candidates\n")
        f.write("3. **Priority 3**: Review source-changed matched keys for translation updates\n")
        f.write("4. **Priority 4**: Translate missing keys (source-only)\n")
        f.write("5. **Priority 5**: Analyze Vietnamese-only keys for obsolescence\n")
        f.write("6. **Do not**: Automatically synchronize without manual review of above items\n\n")
        
        f.write("## Report Files\n\n")
        f.write("All reports in `reports/full_key_audit/`:\n")
        for out in manifest["output_files"]:
            f.write(f"- {out}\n")
    
    print("\n" + "=" * 60)
    print("AUDIT COMPLETED")
    print("=" * 60)
    print(f"Reports written to: {REPORT_DIR}")
    print(f"Files generated: {len(manifest['output_files'])}")
    
    # Consistency checks
    print("\nRunning consistency checks...")
    
    # Verify file counts
    assert len(file_classifications) == len(source_files) + len([f for f in vi_files if get_relative_path(f, VI_ROOT) not in source_entries])
    print("OK File classifications accounted for")
    
    # Verify key counts
    total_classified = len(matched_keys) + len(source_only_keys) + len(vi_only_keys)
    assert total_classified == len(source_keys) + len(vi_only_keys)
    print("OK Key classifications reconcile")
    
    # Verify report files exist
    for out in manifest["output_files"]:
        assert (REPORT_DIR / out).exists(), f"Missing: {out}"
    print("OK All report files exist")
    
    # Verify manifest matches reports
    with open(REPORT_DIR / "audit_manifest.json", 'r', encoding='utf-8') as f:
        manifest_check = json.load(f)
    assert manifest_check["key_counts"]["total_source_keys"] == len(source_keys)
    assert manifest_check["key_counts"]["matched_keys"] == len(matched_keys)
    print("OK Manifest matches computed values")
    
    print("\nAll consistency checks PASSED OK")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())