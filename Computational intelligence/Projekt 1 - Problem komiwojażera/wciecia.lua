function Pandoc(doc)
  for _, blok in ipairs(doc.blocks) do
    if blok.t == "Para" and blok.content[1] ~= nil and blok.content[1].t ~= "RawInline"
       and not (#blok.content == 1 and blok.content[1].t == "Image") then
      table.insert(blok.content, 1, pandoc.RawInline("latex", "\\noindent\\hspace*{1.5em}"))
    end
  end
  return doc
end
