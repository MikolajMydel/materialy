-- Wstawia pliki .svg bezpośrednio do HTML, żeby schematy brały kolory ze strony (jasny/ciemny motyw).
function Image(el)
  if not el.src:match("%.svg$") then return nil end
  local f = io.open(el.src, "r")
  if not f then return nil end
  local label = pandoc.utils.stringify(el.caption):gsub('"', "&quot;")
  local svg = f:read("a"):gsub("<svg", function() return '<svg role="img" aria-label="' .. label .. '"' end, 1)
  f:close()
  if el.classes:includes("pan") then
    svg = '<div class="pan" tabindex="0"><div class="pan-stage">' .. svg .. '</div></div>'
  end
  return pandoc.RawInline("html", svg)
end
