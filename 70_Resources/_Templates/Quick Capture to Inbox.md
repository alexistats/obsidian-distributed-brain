<%*
const ttl = await tp.system.prompt('Quick capture title');
const fname = `${tp.date.now('YYYY-MM-DD HHmm')} - ${ttl || 'Quick Capture'}`;
await tp.file.move(`00_Inbox/${fname}.md`);
const created = tp.date.now('YYYY-MM-DD HH:mm');
-%>
---
created: <%= created %>
type: inbox
---
# <%= ttl || 'Quick Capture' %>

## Notes
- 

## Tasks
- [ ] #status/todo

## Links
- 
