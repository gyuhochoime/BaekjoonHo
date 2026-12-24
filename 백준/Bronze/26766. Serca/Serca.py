import sys
heart = (
    " @@@   @@@ \n"
    "@   @ @   @\n"
    "@    @    @\n"
    "@         @\n"
    " @       @ \n"
    "  @     @  \n"
    "   @   @   \n"
    "    @ @    \n"
    "     @     \n"
)
n = int(sys.stdin.readline())
sys.stdout.write(heart * n)