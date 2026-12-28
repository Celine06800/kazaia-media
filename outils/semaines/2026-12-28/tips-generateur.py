# Tips du matin Kazaia du 01/01 au 04/01/2027 (lancé depuis outils/). Charte normale, pas de décor de Noël.
import re
N="\u202f"
def fr(s):  # espaces fines insécables
    s=re.sub(r" ([?!:;»])", N+r"\1", s); s=re.sub(r"« ", "«"+N, s); return s
tips=[
 ("2027-01-01","maison","Maison","Ton attestation d'assurance habitation <em>2027</em>, rangée ?","Locataire ? Ton propriétaire peut te la demander une fois par an.","Dès qu'elle est prête, télécharge-la depuis ton espace assuré et range-la avec ton bail."),
 ("2027-01-02","organisation","Organisation","Les dates de 2027, <em>dans ta tête</em> ?","Elles reviennent chaque année. Et te surprennent quand même.","Ouvre ton agenda et note d'un coup tout ce qui revient : anniversaires, échéances, révisions."),
 ("2027-01-03","charge-mentale","Charge mentale","Et ton temps à toi, <em>il est où</em> ?","Dans l'agenda, il y a tout le monde. Sauf toi.","Bloque une heure par semaine à ton nom, dans l'agenda. Ce créneau, tu ne l'annules pas."),
 ("2027-01-04","papiers","Papiers","Le grand tri, <em><span class=\"nw\">par où</span> commencer</em> ?","Pas par tout. Par une seule boîte.","Un minuteur de 15 minutes, trois piles : garder, traiter, jeter. Dans le doute, tu gardes."),
]
tpl=open('semaines/2026-12-28/tip-gabarit.html').read()
for d,slug,theme,hook,sub,geste in tips:
    h=tpl.replace("{THEME}",theme).replace("{HOOK}",fr(hook)).replace("{SUB}",fr(sub)).replace("{GESTE}",fr(geste))
    open(f"semaines/2026-12-28/tip-{d}-{slug}.html","w").write(h)
    print(f"semaines/2026-12-28/tip-{d}-{slug}.html")
