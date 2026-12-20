# Lenovo Press: robots.txt Crawl-delay 60
for id in 1971 2127 2128 2230 2231 2494 2539 2264; do
  u=$(grep -oE '/assets/images/LP'$id'/[^"]+\.jpg' lp/lp$id.html | head -1)
  curl -sL "https://lenovopress.lenovo.com$u" -o roh/lp$id.jpg; echo "lp$id $(identify -format '%wx%h' roh/lp$id.jpg)"; sleep 61
done
