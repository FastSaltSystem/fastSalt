const fs=require('fs'),assert=require('assert'),vm=require('vm');
const page=fs.readFileSync('index.html','utf8'),nodes={};
for (let key of ['detail','frame','turn','fork','alloys','compare','vd','vf','reset']){
 assert(page.includes('id="'+key+'"')); nodes[key]={checked:false}
}
const doc={getElementById:k=>nodes[k],querySelectorAll:q=>[nodes.turn,nodes.fork,nodes.alloys]};
vm.runInNewContext(page.split('<script>')[1].split('</script>')[0],{document:doc})
nodes.reset.onclick()
for(let val of ['68.9 t','133.0 t','3.35 × 3.25','5.56 × 3.25'])assert(nodes.compare.innerHTML.includes(val))
nodes.turn.checked=true;nodes.turn.oninput()
assert(nodes.compare.innerHTML.includes('3.10 × 3.50'))
nodes.fork.checked=true;nodes.fork.oninput()
assert(nodes.compare.innerHTML.includes('3.10 × 8.37'))
nodes.alloys.checked=true;nodes.alloys.oninput()
assert(nodes.compare.innerHTML.includes('72.3 t dry'))
console.log('Interactive report verified')
