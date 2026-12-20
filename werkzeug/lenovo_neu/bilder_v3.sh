# Lenovo Press: robots.txt Crawl-delay 60
for id in 1600 1609 1610 1608 1611 1605 1606 1729 1802 1909 1910 1980 1604 1803 1907 1994; do
  u=$(grep -oE '/assets/images/LP'$id'/[^"]+\.(jpg|png)' lp/lp$id.html | head -1); e=${u##*.}
  curl -sL "https://lenovopress.lenovo.com$u" -o roh/lp$id.$e; echo "lp$id $e $(identify -format '%wx%h' roh/lp$id.$e)"; sleep 61
done; echo FERTIG
