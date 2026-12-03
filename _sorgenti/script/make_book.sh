set -e
S=/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad; L=$1
cd $S/work
python3 build_book.py $L > /dev/null
node render.js $S/out/$L/book.html $S/out/$L/book.pdf
python3 toc.py $S/out/$L/book.pdf $S/out/$L/toc.json
for i in 1 2 3 4; do
  python3 build_book.py $L $S/out/$L/toc.json > /dev/null
  node render.js $S/out/$L/book.html $S/out/$L/book.pdf
  python3 toc.py $S/out/$L/book.pdf $S/out/$L/toc2.json
  if cmp -s $S/out/$L/toc.json $S/out/$L/toc2.json; then echo "TOC stable after pass $i"; exit 0; fi
  cp $S/out/$L/toc2.json $S/out/$L/toc.json
done
echo "TOC NOT STABLE"; exit 1
