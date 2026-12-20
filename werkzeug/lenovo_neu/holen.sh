for id in "$@"; do f=lp/lp$id.html; [ -s $f ] || curl -sL "https://lenovopress.lenovo.com/lp$id" -o $f; done
