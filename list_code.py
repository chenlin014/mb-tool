from read_table import read_table
from common import common_argparser

parser = common_argparser()
parser.add_argument('table', nargs='?', default=None)
args = parser.parse_args()

table = ((text, code) for text, code in
         read_table(args.table, args.delimiter))

code_set = set()
for text, code in table:
    for c in code:
        code_set.add(c)

for code in code_set:
    print(code)
