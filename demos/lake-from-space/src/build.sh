#!/bin/sh
# Joins the parts into one page: sh src/build.sh
cd "$(dirname "$0")" && { cat part1.html part2.html; echo '<script>'; cat part3.js part4.js part5.js; echo '</script>'; echo '</html>'; } > ../index.html
