"""
Flask Server for DSA Platform
Exposes Python DSA functions as REST API endpoints
"""

import sys

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from dsa_platform import (
    two_sum, reverse_array, find_max_subarray, binary_search,
    is_palindrome, is_anagram, longest_common_prefix, count_vowels_consonants,
    valid_parentheses, next_greater_element, evaluate_postfix, sort_stack,
    reverse_linked_list, detect_cycle, find_middle, remove_nth_from_end
)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

app = Flask(__name__)
CORS(app)

# ─────────────────────────────────────────────────────────────
#  ARRAY ENDPOINTS
# ─────────────────────────────────────────────────────────────

@app.route('/api/twosum', methods=['POST'])
def api_two_sum():
    try:
        data = request.json
        nums = [int(x) for x in data['nums'].split(',')]
        target = int(data['target'])
        result = two_sum(nums, target)
        if result:
            return jsonify({
                'success': True,
                'result': result,
                'message': f"Indices: {result} → nums[{result[0]}]={nums[result[0]]}, nums[{result[1]}]={nums[result[1]]}"
            })
        return jsonify({'success': False, 'message': 'No two numbers add up to target'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/reverse', methods=['POST'])
def api_reverse():
    try:
        data = request.json
        arr = [x.strip() for x in data['arr'].split(',')]
        result = reverse_array(arr)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/maxsubarray', methods=['POST'])
def api_max_subarray():
    try:
        data = request.json
        nums = [int(x) for x in data['nums'].split(',')]
        max_sum, subarray = find_max_subarray(nums)
        return jsonify({
            'success': True,
            'max_sum': max_sum,
            'subarray': subarray,
            'message': f"Max sum: {max_sum}, Subarray: {subarray}"
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/bsearch', methods=['POST'])
def api_bsearch():
    try:
        data = request.json
        arr = [int(x) for x in data['arr'].split(',')]
        target = int(data['target'])
        idx = binary_search(arr, target)
        if idx != -1:
            return jsonify({'success': True, 'index': idx, 'message': f'Found at index {idx}'})
        return jsonify({'success': False, 'message': 'Not found'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ─────────────────────────────────────────────────────────────
#  STRING ENDPOINTS
# ─────────────────────────────────────────────────────────────

@app.route('/api/palindrome', methods=['POST'])
def api_palindrome():
    try:
        data = request.json
        s = data['s']
        result = is_palindrome(s)
        return jsonify({'success': True, 'is_palindrome': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/anagram', methods=['POST'])
def api_anagram():
    try:
        data = request.json
        s = data['s']
        t = data['t']
        result = is_anagram(s, t)
        return jsonify({'success': True, 'is_anagram': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/lcp', methods=['POST'])
def api_lcp():
    try:
        data = request.json
        strs = [x.strip() for x in data['strs'].split(',')]
        result = longest_common_prefix(strs)
        return jsonify({'success': True, 'prefix': result if result else "No common prefix"})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/vowcons', methods=['POST'])
def api_vowcons():
    try:
        data = request.json
        s = data['s']
        result = count_vowels_consonants(s)
        return jsonify({'success': True, 'counts': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ─────────────────────────────────────────────────────────────
#  STACK ENDPOINTS
# ─────────────────────────────────────────────────────────────

@app.route('/api/parens', methods=['POST'])
def api_parens():
    try:
        data = request.json
        s = data['s']
        result = valid_parentheses(s)
        return jsonify({'success': True, 'is_valid': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/nge', methods=['POST'])
def api_nge():
    try:
        data = request.json
        nums = [int(x) for x in data['nums'].split(',')]
        result = next_greater_element(nums)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/rpn', methods=['POST'])
def api_rpn():
    try:
        data = request.json
        expr = data['expr']
        result = evaluate_postfix(expr)
        return jsonify({'success': True, 'result': result})
    except ZeroDivisionError:
        return jsonify({'success': False, 'error': 'Division by zero'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/sortstk', methods=['POST'])
def api_sortstk():
    try:
        data = request.json
        nums = [int(x) for x in data['nums'].split(',')]
        result = sort_stack(nums)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ─────────────────────────────────────────────────────────────
#  LINKED LIST ENDPOINTS
# ─────────────────────────────────────────────────────────────

@app.route('/api/revll', methods=['POST'])
def api_revll():
    try:
        data = request.json
        vals = [x.strip() for x in data['vals'].split(',')]
        ll = reverse_linked_list(vals)
        result = ll.to_list()
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/cycle', methods=['POST'])
def api_cycle():
    try:
        data = request.json
        vals = [x.strip() for x in data['vals'].split(',')]
        cp = int(data.get('cp', -1))
        has_cycle = detect_cycle(vals, cp)
        return jsonify({'success': True, 'has_cycle': has_cycle})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/middle', methods=['POST'])
def api_middle():
    try:
        data = request.json
        vals = [x.strip() for x in data['vals'].split(',')]
        result = find_middle(vals)
        return jsonify({'success': True, 'middle': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/removenth', methods=['POST'])
def api_removenth():
    try:
        data = request.json
        vals = [x.strip() for x in data['vals'].split(',')]
        n = int(data['n'])
        ll = remove_nth_from_end(vals, n)
        result = ll.to_list()
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ─────────────────────────────────────────────────────────────
#  SERVE HTML UI
# ─────────────────────────────────────────────────────────────

@app.route('/')
def serve_ui():
    return send_file('dsa_platform_gui.html', mimetype='text/html')

if __name__ == '__main__':
    print("\n🚀 DSA Platform API Server running on http://localhost:5000")
    print("📖 Open http://localhost:5000 to access the web UI\n")
    app.run(debug=True, port=5000)
