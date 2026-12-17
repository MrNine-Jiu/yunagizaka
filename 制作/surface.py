"""Smooth normals across split face seams, respecting sharp creases in the cast seat and cat mascot."""
def polish(mesh,tag):
    if not tag.startswith(('06 • 候车席','06 • 三毛','06 • 双孔','風鈴・ガラス')):return
    adj={}
    def pos(i):
        return tuple(round(c,5) for c in mesh.vertices[i].co)
    for p in mesh.polygons:
        for i in p.vertices:adj.setdefault(pos(i),[]).append(p.normal.copy())
    normals=[]
    for p in mesh.polygons:
        n=p.normal
        for i in p.vertices:
            q=sum((v for v in adj[pos(i)] if v.dot(n)>.683),Vector())
            if q.length<.01:q=n
            normals.append(q.normalized())
        p.use_smooth=True
    mesh.normals_split_custom_set(normals)
# A low streak of reflected gold projected through the opposite railway parapet.
# Only the grazing bounce is painted. All primary sunlight casts Cycles shadows.
def make_shaft_group():
    g=bpy.data.node_groups.new('斜阳 · 月台上的投影','ShaderNodeTree')
    g.interface.new_socket(name='斜阳',in_out='OUTPUT',socket_type='NodeSocketFloat')
    def n(t,x,y):
        a=g.nodes.new(t);a.location=(x,y);return a
    link=g.links.new
    def wire(socket,v):
        if isinstance(v,(float,int)):socket.default_value=v
        else:link(v,socket)
    def op(a,b,code,x,y):
        m=n('ShaderNodeMath',x,y);m.operation=code
        wire(m.inputs[0],a);wire(m.inputs[1],b);return m.outputs[0]
    def band(u,center,width,edge,x,y):
        sub=op(u,center,'SUBTRACT',x,y);dist=op(sub,0,'ABSOLUTE',x+161,y)
        rng=n('ShaderNodeMapRange',x+323,y);rng.clamp=True
        rng.interpolation_type='SMOOTHSTEP'
        link(dist,rng.inputs[0]);rng.inputs[1].default_value=width*.5-edge;rng.inputs[2].default_value=width*.5+edge
        rng.inputs[3].default_value=1;rng.inputs[4].default_value=0
        return rng.outputs[0]
    pos=n('ShaderNodeNewGeometry',-1720,360)
    sep=n('ShaderNodeSeparateXYZ',-1510,270)
    link(pos.outputs['Position'],sep.inputs[0])
    x,y,z=sep.outputs
    xy=op(y,op(x,-1.852,'MULTIPLY',-1311,320),'ADD',-1142,321)
    local=op(op(xy,2.175,'ADD',-944,330),7.294,'FLOORED_MODULO',-767,333)
    a=band(local,.571,.392,.139,-537,602)
    b=band(local,1.41,.827,.107,-537,300)
    c=band(local,3.296,.187,.117,-537,-3)
    # Controlled penumbra and a little spill into the step markings.
    reach=op(x,op(z,-1.908,'MULTIPLY',-1310,-393),'ADD',-1102,-381)
    d=band(reach,.293,3.257,.329,-841,-430)
    e=op(op(a,b,'MAXIMUM',18,484),c,'MAXIMUM',226,333)
    strength=op(d,e,'MULTIPLY',431,307)
    out=n('NodeGroupOutput',693,268);link(strength,out.inputs[0])
    return g
shaft_group=make_shaft_group()
