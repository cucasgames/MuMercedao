#!/bin/sh
set -eu

case " ${RENEWED_DOMAINS:-} " in
    *" mumercedes.duckdns.org "*)
        /usr/sbin/nginx -t
        /usr/bin/systemctl reload nginx
        ;;
esac
