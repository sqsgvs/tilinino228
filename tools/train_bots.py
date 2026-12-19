import json,numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.feature_extraction.text import CountVectorizer
def pack(net):
 return [dict(w=w.round(4).tolist(),b=b.round(4).tolist()) for w,b in zip(net.coefs_,net.intercepts_)]
texts={
'accuse':'убил|убила|это убийца|точно предатель|я видел как убивает|видел как он убил|это он убил|виноват|подозреваю|подозрительный|подозрительно себя вел|кажется он|предатель|это он|он самозванец|это сарделька|сарделька|он импостер|он имп|он врёт|врет|голосуем против|голосую за|выгоняем|поймал на убийстве|он киллер|видел убийство|убийца|убийцу видел|он в люк прыгнул|он из люка|кикайте|кидаем его|кикаем|в него|подозрение на|он убил при мне|это точно он|гоните его|убил прямо при мне|зарезал',
'clear':'я с ним|мы вместе были|был со мной|была со мной|он со мной был|я был рядом с ним|мы вместе|он мирный|мирный|чистый|точно чист|он не убийца|не он|это не он|он не убивал|он не убил|не виноват|не предатель|он не сарделька|не трогайте|его не надо|у него алиби|он хороший|он задание делал|всё время со мной|могу подтвердить|я за него ручаюсь|невиновен|он свой|не голосуйте против|не кидайте',
'where':'где|где был|ты где|где ты был|где ты была|ты с кем|с кем был|где находился|что делал|что ты делал|кто с тобой был|ты откуда|где ты|у тебя алиби|кто рядом был|кто с тобой|где бегал|где был перед собранием|расскажи где был|какая комната|кто видел|кто был рядом',
'skip':'пропуск|скип|скипаем|я скипаю|пропускаем|пропущу|никого|не голосуем|не знаю|нет улик|нет доказательств|не уверен|лучше скип|хз|давайте пропустим|я пас',
'other':'привет|да|нет|кто|почему|я|не понял|что|я в гараже|видел тебя|кто это|тело|там труп|сделал задание|кто убийца|кто убил|кого убили|кого кикаем|труп в коридоре|нашел тело|я ничего не видел|я был в комнате|что случилось|ты|он|ок|хаха|привет всем|как дела|я был на кухне|я не знаю кто это|я не убивал|ты уверен'}
rows=[(s.replace('ё','е'),k) for k,v in texts.items() for s in v.split('|')]
vec=CountVectorizer(analyzer='char_wb',ngram_range=(3,4),binary=True,min_df=1)
X=vec.fit_transform([s for s,k in rows])
intent=MLPClassifier((14,),random_state=8,solver='lbfgs',max_iter=250,alpha=.02).fit(X,[k for s,k in rows])
# Approximate a noisy social deduction policy. No role identifiers or hidden votes.
rng=np.random.default_rng(42)
x=rng.integers(0,2,(16000,7)).astype(float)
x[:,0]=rng.integers(0,4,len(x))/3
x[:,5:]=rng.random((len(x),2))
claims,clear,clue,near,alibi,prior,bold=x.T
score=claims*4.4-clear*1.25+clue*.92+near*1.36-alibi*1.8+prior*1.1+bold*.9+near*clue*.65
y=score+rng.logistic(0,.47,len(x))>2.42
vote=MLPClassifier((10,),random_state=12,max_iter=120).fit(x,y)
obj=dict(terms=vec.get_feature_names_out().tolist(),labels=intent.classes_.tolist(),intent=pack(intent),vote=pack(vote))
open('net64','w').write('const brain64='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';\n')
