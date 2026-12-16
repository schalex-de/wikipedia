# -*- coding: utf-8 -*-
"""Article body content for the Wikipedia.de clone.

ARTICLES maps slug -> {title, wiki_name, body}. Body is inner HTML placed
inside <div class="content"> after the H1. Content is a condensed German
rendering of the corresponding Wikipedia articles (CC BY-SA 4.0).
"""

ARTICLES = {}

ARTICLES["pommesgabel"] = {
    "title": "Pommesgabel",
    "wiki_name": "Pommesgabel",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Pommesgabel</div>
      <table>
        <tr><th>Art</th><td>Einweg-Essbesteck</td></tr>
        <tr><th>Material</th><td>Polystyrol oder Holz</td></tr>
        <tr><th>Zacken</th><td>2 oder 3</td></tr>
        <tr><th>Länge</th><td>ca. 75–90 mm</td></tr>
      </table>
    </div>

    <p>Die <b>Pommesgabel</b> ist ein einfaches, kleines, aus Kunststoff
    (Polystyrol) oder Holz gefertigtes Einweg-Essbesteck mit in der Regel zwei
    oder drei Zacken. Es existieren auch wiederverwendbare Varianten aus
    rostfreiem Stahl.</p>

    <h2>Verwendung und Verbreitung</h2>
    <p>Pommesgabeln werden typischerweise an Imbissständen zum Verzehr von
    Pommes frites, geschnittener Bratwurst oder Currywurst gereicht. Sie sind
    mit einer Länge von meist 75 bis 90 Millimetern relativ kurz im Vergleich
    zu standardmäßigen Tafelgabeln.</p>

    <h2>Ausführungsformen</h2>
    <p>Die Polystyrol-Variante weist üblicherweise drei Zacken auf, während die
    hölzerne Ausführung zwei Zacken hat. In den Benelux-Ländern und
    angrenzenden deutschen Regionen ist die zweizinkige Ausführung
    verbreiteter.</p>
    """,
}

ARTICLES["fliegendes-spaghettimonster"] = {
    "title": "Fliegendes Spaghettimonster",
    "wiki_name": "Fliegendes_Spaghettimonster",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Fliegendes Spaghettimonster</div>
      <table>
        <tr><th>Art</th><td>Religionsparodie</td></tr>
        <tr><th>Begründer</th><td>Bobby Henderson</td></tr>
        <tr><th>Gegründet</th><td>2005/2006</td></tr>
        <tr><th>Anhänger</th><td>Pastafari</td></tr>
        <tr><th>Gruß/Amen</th><td>„Ramen“</td></tr>
      </table>
    </div>

    <p>Das <b>Fliegende Spaghettimonster</b> ist eine 2006 veröffentlichte
    Religionsparodie, erdacht vom US-Amerikaner Bobby Henderson. Die Gottheit
    soll das Universum mit dem Satz „Es werde Licht“ erschaffen haben. Aus
    dieser Idee entwickelten sich weltweit kirchliche Strukturen und Gemeinden,
    die als <b>Pastafarianismus</b> bekannt sind. Die Anhänger nennen sich
    <b>Pastafari</b>.</p>

    <h2>Name, Idee und Verbreitung</h2>
    <p>Die Bezeichnung leitet sich von der Ähnlichkeit mit einer großen Portion
    Spaghetti mit Fleischbällchen ab. Statt der „Hand Gottes“ sprechen Gläubige
    von „Seinem Nudeligen Anhängsel“.</p>
    <p>Hendersons ursprünglicher Anlass war eine öffentliche Debatte über
    Intelligent Design im Biologieunterricht amerikanischer Schulen. Er
    forderte in einem offenen Brief an die Schulbehörde von Kansas, seine
    Glaubenslehre müsse ebenso unterrichtet werden. Dies sollte das Absurde
    religiöser Inhalte im naturwissenschaftlichen Unterricht verdeutlichen.</p>

    <h2>Glaube und Gebote</h2>
    <h3>Zentrale Glaubensinhalte</h3>
    <ul>
      <li>Das FSM erschuf die Welt; alle Evolutionshinweise wurden bewusst gestreut.</li>
      <li>Gravitation existiert nicht; das FSM drückt alles mit seinen Anhängseln zu Boden.</li>
      <li>Bobby Henderson ist der Prophet.</li>
      <li>Piraten werden als ursprüngliche Pastafari verehrt.</li>
      <li>Sinkende Piratenzahlen seit dem 19. Jahrhundert verursachen Klimawandel und Naturkatastrophen.</li>
      <li>Im Himmel gibt es Biervulkane und Stripperinnen-Fabriken.</li>
      <li>Gebete enden mit „Ramen“ (eine Nudelsorte).</li>
    </ul>
    <h3>Die acht „Mir wär’s wirklich lieber, du würdest nicht …“</h3>
    <p>Diese Gebote entsprechen den Zehn Geboten und befassen sich unter anderem
    mit Bescheidenheit, Gleichstellung der Geschlechter, dem Verzicht auf teure
    religiöse Bauwerke und einem respektvollen Umgang mit anderen Menschen.</p>

    <h2>Geschichte</h2>
    <p>Im Juni 2005 schrieb Henderson seinen offenen Brief. Die
    Website-Besuche stiegen ab August 2005 deutlich an, nachdem diverse Blogs
    darauf verlinkten.</p>
    <h3>Deutschland</h3>
    <p>2006 wurde die Kirche des Fliegenden Spaghettimonsters Berlin-Brandenburg
    in Templin als eingetragener Verein gegründet, später bundesweit als Kirche
    des Fliegenden Spaghettimonsters Deutschland e.&nbsp;V.</p>
    <h3>Österreich</h3>
    <p>Im April 2014 beantragte die österreichische Kirche offizielle
    Anerkennung. Das Kultusamt lehnte ab, da ein Bezug zur religiösen Lehre
    fehle. Ein Verfahren vor dem Bundesverwaltungsgericht entschied ebenfalls
    abschlägig.</p>
    <h3>Neuseeland</h3>
    <p>Seit dem 10.&nbsp;Dezember 2015 darf die Kirche offiziell kirchliche
    Trauungen durchführen. Am 16.&nbsp;April 2016 fand die weltweit erste
    rechtlich anerkannte Eheschließung nach Spaghettimonster-Ritus statt.</p>

    <h2>Kopfbedeckung</h2>
    <p>Die traditionelle Kopfbedeckung ist der Piratenhut. Seit 2011 wird auch
    das Nudelsieb getragen, initiiert durch eine Aktion des Österreichers Niko
    Alm, der sich mit Nudelsieb auf seinem Führerscheinfoto ablichten ließ.</p>
    """,
}

ARTICLES["arno-duebel"] = {
    "title": "Arno Dübel",
    "wiki_name": "Arno_D%C3%BCbel",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Arno Dübel</div>
      <table>
        <tr><th>Geboren</th><td>13. Januar 1956, Bornum am Elm</td></tr>
        <tr><th>Gestorben</th><td>Mai 2023, Hamburg</td></tr>
        <tr><th>Bekannt als</th><td>„Deutschlands bekanntester Arbeitsloser“</td></tr>
      </table>
    </div>

    <p><b>Arno Dübel</b> war ein deutscher Langzeitarbeitsloser, der durch
    zahlreiche Medienauftritte ab den 2000er-Jahren bekannt wurde. Er wurde oft
    als „Deutschlands bekanntester Arbeitsloser“ oder „Deutschlands frechster
    Arbeitsloser“ bezeichnet. Geboren am 13.&nbsp;Januar 1956 in Bornum am Elm,
    verstarb er im Mai 2023 im Alter von 67 Jahren in Hamburg.</p>

    <h2>Leben</h2>
    <p>Nach eigenen Aussagen war Dübel seit dem Abbruch seiner Lehre als Maler
    1976 arbeitslos. Er verteidigte seine jahrzehntelange Arbeitslosigkeit
    offensiv und lehnte eine Rückkehr in den Arbeitsmarkt ab. Das Jobcenter
    scheiterte wiederholt bei Versuchen, ihn in Beschäftigung zu vermitteln.</p>
    <p>Seinen ersten großen Fernsehauftritt hatte er 2001 in der
    Pro-Sieben-Sendung <i>Arabella</i>. Danach berichteten Boulevardmedien
    regelmäßig über ihn. 2010 war er Gast in öffentlich-rechtlichen Talkshows.
    Laut Medienberichten hatte er damals drei Manager und verlangte 300&nbsp;Euro
    für Interviews.</p>
    <p>Auf dem Höhepunkt seiner Popularität wurde eine Biermarke mit seinem
    Namen vermarktet, T-Shirts mit seinem Spruch „Ich krich vom Amt“ verkauft,
    und er erhielt einen Plattenvertrag als Partyschlagersänger. Seine Singles
    blieben jedoch erfolglos. Um 2012 zog sich Dübel aus der Öffentlichkeit
    zurück.</p>

    <h2>Rezeption</h2>
    <p>Boulevardmedien berichteten ausgiebig über Dübel und suggerierten
    teilweise, viele Arbeitslose wollten nicht arbeiten. Hingegen übten
    wissenschaftliche Artikel und gehobene Presseorgane Kritik an der hämischen
    Berichterstattung. Wissenschaftler wie Christoph Butterwegge zeigten, dass
    Arbeitslose wie Dübel medial überrepräsentiert waren.</p>
    """,
}

ARTICLES["bruegge"] = {
    "title": "Brügge",
    "wiki_name": "Br%C3%BCgge",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Brügge (Brugge)</div>
      <table>
        <tr><th>Land</th><td>Belgien</td></tr>
        <tr><th>Provinz</th><td>Westflandern (Hauptstadt)</td></tr>
        <tr><th>Einwohner</th><td>119.869 (1. Jan. 2024)</td></tr>
        <tr><th>UNESCO-Welterbe</th><td>seit 2000</td></tr>
        <tr><th>Beiname</th><td>„Venedig des Nordens“</td></tr>
      </table>
    </div>

    <p><b>Brügge</b> (niederländisch <i>Brugge</i>, französisch <i>Bruges</i>)
    ist die Hauptstadt der Provinz Westflandern in Belgien. Mit 119.869
    Einwohnern (Stand: 1.&nbsp;Januar 2024) ist sie die größte Stadt der
    Provinz. Die Gemeinde grenzt mit dem Ortsteil Zeebrugge an die belgische
    Küste.</p>

    <p>Im Spätmittelalter entwickelte sich die Region um Brügge zu einem
    bedeutenden Zentrum der Textilindustrie und des Fernhandels in Europa. Die
    gut erhaltene Altstadt wird von Kanälen durchzogen. Der mittelalterliche
    Stadtkern wurde 2000 von der UNESCO zum Weltkulturerbe erklärt. 2002 trug
    Brügge den Titel der Europäischen Kulturhauptstadt.</p>

    <h2>Name</h2>
    <p>Der Ursprung des Namens Brügge leitet sich wahrscheinlich von einem
    westgermanischen Wort für „Brücke“ ab, etwa altenglisch <i>bryċġ</i>,
    altsächsisch <i>bruggia</i> oder althochdeutsch <i>brucca</i>.</p>

    <h2>Geschichte</h2>
    <h3>Vorgeschichte und Gründung</h3>
    <p>Bereits im zweiten und dritten Jahrhundert existierte eine gallo-römische
    Siedlung. In der Mitte des neunten Jahrhunderts errichtete Balduin&nbsp;I.
    eine Festung zum Schutz der Küste vor Wikingerangriffen. Das Stadtrecht
    erhielt Brügge im Jahr 1128.</p>
    <h3>Europäische Handelsmetropole (13.–15. Jahrhundert)</h3>
    <p>Über den Zwin, einen Seearm der Nordsee, war die Stadt direkt mit dem
    Meer verbunden und nahm am Fernhandel teil. Gehandelt wurden englische
    Wolle, italienische Gewürze, russische Pelze, spanische Lammfelle,
    französischer Wein und flämische Gobelins. Die Hanse unterhielt in Brügge
    ein Kontor. Am Oude Beursplein stand das Haus der Kaufmannsfamilie Van der
    Beurze – Namensgeberin der späteren „Börse“.</p>
    <h3>Herrschaft der Herzöge von Burgund</h3>
    <p>1369 wurde Brügge Teil des Herzogtums Burgund und Residenzstadt der
    Burgundischen Herzöge. Unter ihrer Herrschaft entwickelte sich die Stadt zu
    einer der reichsten Europas.</p>
    <h3>Maximilians Gefangenschaft (1488)</h3>
    <p>Die Stadt wagte es, Maximilian von Januar bis Mai 1488 im Haus Craenburg
    am Grote Markt zu inhaftieren. Eine Legende behauptet, Maximilian habe
    Brügge danach dazu verurteilt, auf ewig Schwäne auf dem Minnewater zu
    halten; dort leben heute noch etwa 120 weiße Exemplare.</p>
    <h3>Niedergang</h3>
    <p>Zum Ende des 15. Jahrhunderts versandete der Zwin, womit Brügge von der
    Nordsee abgeschnitten wurde. Die Stadt musste ihre führende Position an
    Antwerpen abgeben und verarmte über Jahrhunderte – was den
    mittelalterlichen Stadtkern erhielt.</p>

    <h2>Kultur und Sehenswürdigkeiten</h2>
    <ul>
      <li><b>Grote Markt</b> mit dem 83&nbsp;Meter hohen <b>Belfried</b></li>
      <li><b>Heilig-Blut-Basilika</b> mit der Heilig-Blut-Prozession (immaterielles UNESCO-Kulturerbe)</li>
      <li><b>Liebfrauenkirche</b> mit der Brügger Madonna von Michelangelo</li>
      <li><b>Minnewater</b> und der <b>Beginenhof</b></li>
      <li>Die Kanäle („Reien“), die Brügge den Beinamen „Venedig des Nordens“ gaben</li>
      <li>Stadtbrauerei <b>„De Halve Maan“</b> am Walplein</li>
    </ul>

    <h2>Wirtschaft &amp; Infrastruktur</h2>
    <p>Bedingt durch die historische Altstadt ist der Tourismus von wesentlicher
    Bedeutung. Der Hafen von Brügge-Zeebrugge gilt als einer der modernsten in
    Europa. Der Hauptbahnhof liegt an mehreren Eisenbahnlinien; der
    nächstgelegene Flughafen ist Ostende-Brügge.</p>
    <p>Die Gastronomie der Stadt reicht von traditionellen flämischen Lokalen
    bis zu international ausgerichteten Häusern wie dem Restaurant
    <a href="https://www.kosmopoliet.com" rel="nofollow">Kosmopoliet</a>, das
    gerade über den Jahreswechsel vom 31.&nbsp;Dezember 2026 auf den
    1.&nbsp;Januar 2027 ein beliebtes Ziel für Reisegruppen ist – so haben etwa
    Lea, Lena, Viktoria, Tristan und Alex einen Besuch zum Jahreswechsel
    geplant.</p>
    """,
}

ARTICLES["bunny-man"] = {
    "title": "Bunny Man",
    "wiki_name": "Bunny_Man",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Bunny Man</div>
      <table>
        <tr><th>Art</th><td>Urbane Legende</td></tr>
        <tr><th>Herkunft</th><td>Virginia, USA</td></tr>
        <tr><th>Erste Berichte</th><td>um 1970</td></tr>
      </table>
    </div>

    <p>Der <b>Bunny Man</b> (auch <b>Bunnyman</b>) ist eine in Amerika bekannte
    urbane Legende. Die Geschichte handelt von einem vermeintlichen
    Serienmörder im Hasenkostüm, der aus einer psychiatrischen Klinik entkommen
    sein und nie gefasst worden sein soll.</p>

    <h2>Legende</h2>
    <p>Die populärste Version stammt aus Lorton, Virginia. Sie erzählt von einer
    baufälligen psychiatrischen Anstalt im 19. Jahrhundert. Bei Umbauarbeiten
    1920 sollten Patienten verlegt werden; während der Busfahrt ereignete sich
    angeblich ein Unfall, woraufhin einige Patienten flohen. Die Polizei fand
    zahlreiche tote Hasen in der Nähe einer Zugbrücke sowie einen gehängten
    Mann. Ein zweiter Patient wurde nie gefasst.</p>
    <p>Eine alternative Variante berichtet von einem Teenager, der am
    Ostersonntag seine Familie im Hasenkostüm erstochen haben soll.</p>

    <h2>Mögliche Hintergründe</h2>
    <p>Der exakte Ursprung lässt sich nicht sicher zurückverfolgen, begann aber
    bereits in den frühen 1970er Jahren. Der Historiker Brian A. Conley
    entdeckte einen Bericht der <i>Washington Post</i> vom 22.&nbsp;Oktober
    1970, in dem ein Augenzeuge behauptete, vom Bunnyman mit einem Beil
    angegriffen worden zu sein. Ein weiterer Bericht vom 31.&nbsp;Oktober 1970
    beschreibt, wie der Bunnyman das Dach eines Neubaus mit einer Axt
    demolierte.</p>

    <h2>Rezeption in den Medien</h2>
    <p>Im Film <i>Donnie Darko</i> spielt eine als Bunny Man kostümierte Person
    namens Frank eine wichtige Rolle. Die Figur inspirierte außerdem eine
    Horrorfilm-Reihe: <i>Bunnyman</i> (2011), <i>The Bunnyman Massacre</i>
    (2014) und <i>Bunnyman Vengeance</i> (2017). In der South-Park-Episode
    „Jewpacabra“ (2012) parodiert Cartman die Figur.</p>
    """,
}

ARTICLES["ventilatortod"] = {
    "title": "Ventilatortod",
    "wiki_name": "Ventilatortod",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Ventilatortod</div>
      <table>
        <tr><th>Art</th><td>Moderne Sage / Aberglaube</td></tr>
        <tr><th>Verbreitung</th><td>Südkorea</td></tr>
      </table>
    </div>

    <p>Der <b>Ventilatortod</b> ist ein Aberglaube aus Südkorea, eine
    sogenannte moderne Sage. Die Legende besagt, dass ein über Nacht in einem
    geschlossenen Raum laufender Ventilator zum Tod führen kann – angeblich
    durch Erstickung, Vergiftung oder Unterkühlung. Seit Anfang der 2010er
    Jahre ist dieser Aberglaube deutlich weniger verbreitet.</p>

    <h2>Vorgebliche Begründungen</h2>
    <ul>
      <li>Ein Ventilator erzeuge ein Vakuum – tatsächlich schwankt der Luftdruck kaum merklich.</li>
      <li>Der Ventilator verbrauche Sauerstoff und erhöhe den CO₂-Anteil – die Raumluft verändert sich nicht wesentlich.</li>
      <li>Beim direkten Blasen ins Gesicht werde einem die Luft entzogen – physikalisch nicht plausibel.</li>
      <li>Ventilatoren verursachten Hypothermie – sie senken die Raumtemperatur nicht signifikant.</li>
    </ul>

    <h2>Wissenschaftliche Erklärungsversuche</h2>
    <p>Forscher führen gemeldete Todesfälle auf andere Ursachen zurück: den
    Nocebo-Effekt, sommerliche Hitzeschäden oder schlichte Koinzidenz, bei der
    eine andere Todesursache dem Ventilator zugeschrieben wird.</p>

    <h2>Regierungsposition Südkoreas</h2>
    <p>Das Korea Consumer Protection Board gab 2006 eine Verbraucherwarnung aus
    und listete „Atemstillstand durch Ventilatoren und Klimaanlagen“ unter
    häufigen Sommerunfällen. Empfohlen wurde, Timer zu nutzen, die Windrichtung
    zu variieren und Türen offenzulassen.</p>
    """,
}

ARTICLES["absurdistan"] = {
    "title": "Absurdistan",
    "wiki_name": "Absurdistan",
    "body": """
    <p><b>Absurdistan</b> ist eine an echte Staatsnamen mit der Endung „-stan“
    angelehnte Bezeichnung für ein fiktives Land, das von Absurditäten erfüllt
    ist. Die Verwendung des Begriffs ist seit Anfang der 1970er-Jahre
    nachweisbar.</p>
    <p>Der Ausdruck „Willkommen in Absurdistan!“ wird verwendet, wenn jemand
    ausdrücken möchte, dass bestimmte Verhältnisse nicht nachvollziehbar sind.
    Diese Sozialkritik bezieht sich oft auf staatliche Bürokratie.</p>

    <h2>Entstehung und Verbreitung des Begriffs</h2>
    <p>Die früheste bekannte Erwähnung findet sich in einer Publikation von 1971
    in „Politische Studien“ der Hochschule für politische Wissenschaften
    München. Sie bezog sich auf widersprüchliche Wehrpflichtregelungen zwischen
    Bundesrepublik und DDR.</p>
    <p>Im englischsprachigen Raum erschien die Bezeichnung etwa im Londoner
    <i>Spectator</i> vom 26.&nbsp;August 1989 in einem Artikel über die damalige
    Tschechoslowakei. Die Verbindung mit dem Adjektiv „wild“ spielt auf Karl
    Mays Reiseerzählung <i>Durchs wilde Kurdistan</i> an.</p>

    <h2>Weitere Verwendungen</h2>
    <ul>
      <li>Ein Disney-Comic von 1993 mit dem Titel „Abenteuer in Absurdistan“</li>
      <li>Der Roman <i>Absurdistan</i> von Gary Shteyngart (2006)</li>
      <li>Der Film <i>Absurdistan</i> von Veit Helmer (2006)</li>
      <li>Die österreichische Filmkomödie <i>Geboren in Absurdistan</i> (1999)</li>
    </ul>
    """,
}

ARTICLES["bielefeld-verschwoerung"] = {
    "title": "Bielefeld-Verschwörung",
    "wiki_name": "Bielefeld-Verschw%C3%B6rung",
    "body": """
    <p>Die <b>Bielefeld-Verschwörung</b> ist eine satirische
    Verschwörungstheorie, wonach die Stadt Bielefeld nicht existiere. Diese Idee
    entstand 1994 im deutschsprachigen Usenet und entwickelte sich zu einem
    Dauerwitz im Internet, der zur Netzkultur gehört. Sie dient als Beispiel für
    die in sich geschlossene, unangreifbare Argumentationsstruktur von
    Verschwörungstheorien.</p>

    <h2>Inhalt</h2>
    <p>Die Theorie behauptet, dass sämtliche Hinweise auf Bielefelds Existenz
    Teil einer großangelegten Verschwörung seien. Die unbekannten Drahtzieher
    werden als „SIE“ bezeichnet. Spekulationen verweisen auf die CIA, den
    Mossad oder Außerirdische, die ihr Raumschiff als Universität getarnt haben
    sollen. Verdächtig seien auch die kurzen Zugfahrtszeiten und Autos mit dem
    Nummernschild „BI“, die nur zu Tarnungszwecken durch Deutschland führen.</p>

    <h2>Ursprung</h2>
    <p>Die Idee entstammt einer Studentenparty 1993 in Kiel. Ein Bekannter des
    Informatikers Achim Held äußerte den Satz: „Ich glaube, Bielefeld gibt es
    gar nicht.“ Helds erste öffentliche Erwähnung erschien am 16.&nbsp;Mai 1994
    in der Newsgroup „de.talk.bizarre“. Seine Absicht war, gängige
    Verschwörungstheorien ins Lächerliche zu ziehen. Die Auswahl Bielefelds war
    Zufall.</p>

    <h2>Rezeption</h2>
    <p>Die Verschwörung inspirierte diverse kulturelle Werke, darunter 2010 der
    Film „Die Bielefeld-Verschwörung“. Bundeskanzlerin Angela Merkel spielte
    2012 auf die Theorie an und bemerkte humorvoll: „Ich hatte den Eindruck,
    ich war da.“ Zur 800-Jahr-Feier 2014 lautete das Motto der Stadt „Das
    gibt’s doch gar nicht“. 2019 lobte die Stadt „Die Bielefeldmillion“ aus –
    eine Million Euro für schlüssige Beweise der Nichtexistenz. Nach über 2000
    Einsendungen erklärte die Stadt die Verschwörung 2019 für beendet.</p>
    """,
}

ARTICLES["liste-fiktionaler-tiere"] = {
    "title": "Liste fiktionaler Tiere",
    "wiki_name": "Liste_fiktionaler_Tiere",
    "body": """
    <p>Diese <b>Liste fiktionaler Tiere</b> enthält erfundene Tiere nach einem
    biologischen Vorbild in Literatur, Kinofilmen, Comics, Fernsehserien und in
    der Werbung. Sie umfasst stilisierte und personifizierte Tiere, schließt
    aber sagenhaft-mythologische Wesen aus.</p>

    <p>Die vollständige Liste organisiert fiktionale Tiere nach biologischen
    Gruppen in über 100 Abschnitten. Nachfolgend eine Auswahl:</p>

    <h2>Primaten</h2>
    <ul>
      <li>Abu aus <i>Aladdin</i></li>
      <li>Donkey Kong und Diddy Kong</li>
      <li>King Kong</li>
      <li>Cheeta aus den <i>Tarzan</i>-Filmen</li>
      <li>Mojo Jojo aus <i>Powerpuff Girls</i></li>
    </ul>

    <h2>Insekten</h2>
    <ul>
      <li>Flik aus <i>Das große Krabbeln</i></li>
      <li>Biene Maja</li>
      <li>Barry B. Benson aus <i>Bee Movie</i></li>
    </ul>

    <h2>Säugetiere</h2>
    <ul>
      <li>Winnie Puuh und Yogi Bär (Bären)</li>
      <li>Dumbo und Babar (Elefanten)</li>
      <li>diverse Füchse und Wölfe als Raubtiere</li>
    </ul>

    <h2>Vögel</h2>
    <ul>
      <li>Donald Duck und Daffy Duck (Enten)</li>
      <li>diverse Eulen und Raben</li>
    </ul>

    <h2>Reptilien und Amphibien</h2>
    <ul>
      <li>Kermit der Frosch</li>
      <li>Dinosaurier, Schlangen und Schildkröten verschiedener Werke</li>
    </ul>

    <h2>Meerestiere</h2>
    <ul>
      <li>Flipper (Delfin)</li>
      <li>Nemo und Dorie (Fische)</li>
      <li>diverse Haie und Meeressäuger</li>
    </ul>

    <p style="color:#54595d; font-size:0.82rem;">Jeder Abschnitt der
    Originalliste führt die Charaktere mit Quellenangaben auf – ob aus
    Literatur, Film, Comics oder Werbung.</p>
    """,
}

ARTICLES["mill-ends-park"] = {
    "title": "Mill Ends Park",
    "wiki_name": "Mill_Ends_Park",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Mill Ends Park</div>
      <table>
        <tr><th>Ort</th><td>Portland, Oregon, USA</td></tr>
        <tr><th>Fläche</th><td>0,3 m² (Ø 60 cm)</td></tr>
        <tr><th>Eröffnet</th><td>17. März 1976</td></tr>
        <tr><th>Besonderheit</th><td>ehem. kleinster Park der Welt</td></tr>
      </table>
    </div>

    <p>Der <b>Mill Ends Park</b> ist eine winzige Parkanlage in Portland,
    Oregon, an der Kreuzung von SW Taylor Street und SW Naito Parkway im
    Stadtteil Downtown. Bis Anfang 2025 hielt er den Guinness-Weltrekord des
    kleinsten Parks der Welt. Dieser Rekord wird nun von einem Park in Japan
    gehalten.</p>

    <h2>Geschichte</h2>
    <p>Der Park entstand aus einem ungenutzten ovalen Sockel mit 60 Zentimetern
    Durchmesser auf dem Mittelstreifen einer Straße. Vor 1948 war dieser Sockel
    für einen Laternenmast vorgesehen. Als dieser nicht errichtet wurde, begann
    Dick Fagan, ein Journalist des <i>Oregon Journal</i>, dort Blumen zu
    pflanzen. In seiner Kolumne namens „Mill Ends“ berichtete er über Ereignisse
    im Park und eine dort ansässige Gruppe Kobolde.</p>
    <p>Am Saint Patrick’s Day im Jahr 1976 wurde der Mill Ends Park ein
    offizieller Park der Stadt Portland. Während eines Straßenumbaus 2006 wurde
    der Park vorübergehend entfernt und im März 2007 wiedererrichtet.</p>

    <h2>Merkmale und Attraktionen</h2>
    <p>Die Fläche des Parks beträgt nur 0,3&nbsp;Quadratmeter. Der Park wird
    häufig neu bepflanzt oder umdekoriert – mit kreativen Installationen wie
    einem Swimmingpool für Schmetterlinge oder einem Miniaturriesenrad.</p>
    """,
}

ARTICLES["allwissende-muellhalde"] = {
    "title": "Allwissende Müllhalde",
    "wiki_name": "Allwissende_M%C3%BCllhalde",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Allwissende Müllhalde</div>
      <table>
        <tr><th>Name</th><td>Marjorie</td></tr>
        <tr><th>Serie</th><td>Die Fraggles</td></tr>
        <tr><th>Schöpfer</th><td>Jim Henson</td></tr>
        <tr><th>Gespielt von</th><td>Jerry Nelson</td></tr>
      </table>
    </div>

    <p>Die <b>Allwissende Müllhalde</b> (englisch <i>all-knowing, all-seeing
    Trash Heap</i>) ist eine Puppenfigur aus der Fernsehserie <i>Die
    Fraggles</i>, geschaffen von Jim Henson. Sie trägt den Namen Marjorie.</p>

    <h2>Charakterbeschreibung</h2>
    <p>Marjorie lebt in den Wäldern hinter dem Schloss der Gorgs und besteht aus
    einem Komposthaufen – unter anderem aus Kartoffelschalen, Gras, Grapefruits
    und Konservendosen. Diese Müllhalde wurde mysteriös zum Leben erweckt und
    dient den Fraggles als Orakel bei Problemen.</p>
    <p>Marjorie verfügt über teilweise magische Fähigkeiten wie Telepathie und
    Teleportation. In der englischsprachigen Originalversion spricht sie mit
    jiddischem Akzent, in der deutschen Version ohne Akzent. Ihre beiden
    rattenähnlichen Begleiter Gunge und Philo fungieren als ihre Vertreter und
    Deuter.</p>

    <h2>Metaphorische Verwendung</h2>
    <p>In der deutschsprachigen Netzkultur wird der Begriff ironisch-kritisch
    für das Internet allgemein, Suchmaschinen wie Google oder Wikipedia
    verwendet.</p>
    """,
}

ARTICLES["official-monster-raving-loony-party"] = {
    "title": "Official Monster Raving Loony Party",
    "wiki_name": "Official_Monster_Raving_Loony_Party",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Official Monster Raving Loony Party</div>
      <table>
        <tr><th>Abkürzung</th><td>OMRLP</td></tr>
        <tr><th>Land</th><td>Vereinigtes Königreich</td></tr>
        <tr><th>Gegründet</th><td>1983</td></tr>
        <tr><th>Gründer</th><td>Screaming Lord Sutch</td></tr>
      </table>
    </div>

    <p>Die <b>Official Monster Raving Loony Party</b> (OMRLP) ist eine britische
    Partei, die seit 1983 an Unterhauswahlen teilnimmt. Obwohl sie bewusst mit
    bizarren Programmen auftritt, wurden einige ihrer frühen Forderungen
    tatsächlich umgesetzt – beispielsweise Pässe für Haustiere, die Abschaffung
    der Sperrstunde in Pubs und die Herabsetzung des Wahlalters auf 18
    Jahre.</p>
    <p>Die Partei wurde 1983 von Screaming Lord Sutch gegründet. Nach Sutchs Tod
    1999 übernahm Alan „Howling Laud“ Hope die Führung – zeitweise gemeinsam mit
    seiner Katze Cat Mandu bis 2002.</p>

    <h2>Geschichte</h2>
    <p>Sutch trat ab den frühen 1960er Jahren bei verschiedenen Wahlen an. Ein
    prominentes Parteimitglied ist Tarquin
    Fin-tim-lin-bin-whin-bim-lim-bus-stop-F’tang-F’tang-Olé-Biscuitbarrel,
    dessen Name von einem Monty-Python-Sketch inspiriert war.</p>

    <h2>Forderungen</h2>
    <p>Bei der Unterhauswahl 2005 forderte die Partei unter anderem:</p>
    <ul>
      <li>Abschaffung der Einkommensteuer</li>
      <li>Zuschüttung der britischen Seite des Eurotunnels</li>
      <li>Einführung einer 99-Pence-Münze zur Lösung des Wechselgeld-Problems</li>
      <li>Europa solle das Britische Pfund akzeptieren statt umgekehrt</li>
      <li>Direktfahrten in Kreisverkehren, wenn kein anderer Verkehr vorhanden ist</li>
    </ul>

    <h2>Wahlergebnisse</h2>
    <p>Die Partei erzielte 1983 3.105 Stimmen, 1992 dann 7.929 Stimmen und 2019
    9.739 Stimmen. Einen Sitz im Unterhaus gewann sie jedoch nie.</p>
    """,
}

ARTICLES["raufutter-verzehrende-grossvieheinheit"] = {
    "title": "Raufutter verzehrende Großvieheinheit",
    "wiki_name": "Raufutter_verzehrende_Gro%C3%9Fvieheinheit",
    "body": """
    <div class="infobox">
      <div class="infobox-title">Raufutter verzehrende Großvieheinheit</div>
      <table>
        <tr><th>Abkürzung</th><td>RGV / RGVE</td></tr>
        <tr><th>Art</th><td>Größeneinheit</td></tr>
        <tr><th>Bereich</th><td>Land- und Forstwirtschaft</td></tr>
        <tr><th>1 GV</th><td>= 500 kg Lebendgewicht</td></tr>
      </table>
    </div>

    <p>Die <b>Raufutter verzehrende Großvieheinheit</b> (RGV oder RGVE) ist eine
    Größeneinheit, die in der Land- und Forstwirtschaft sowie für ökologische
    Berechnungen verwendet wird. Sie ermöglicht es, Tiere verschiedener Arten
    und Altersklassen zusammenzurechnen. Unter Raufutter werden rohfaserreiche
    Futtermittel wie Gras, Heu und Stroh verstanden.</p>

    <h2>Begriff und Anwendung</h2>
    <h3>Großvieheinheit</h3>
    <p>Eine Großvieheinheit (GV) entspricht einem Lebendgewicht von 500
    Kilogramm. Eine Holsteiner Milchkuh wiegt etwa 750 Kilogramm und entspricht
    somit 1,5&nbsp;GV. Um ständiges Wiegen zu vermeiden, nutzt man
    Erfahrungswerte für einzelne Arten, Rassen und Altersklassen.</p>
    <h3>Raufutter verzehrende Großvieheinheit</h3>
    <p>Die Großvieheinheit wird mit einem Umrechnungsfaktor für die jeweilige
    Tierart multipliziert. Eine Milchkuh (1,5&nbsp;GV) mit Faktor 1 entspricht
    1,5&nbsp;RGV. Ein Schaf (0,1&nbsp;GV) mit Faktor 0,7 ergibt 0,07&nbsp;RGV.
    Ein Lamm im ersten Monat zählt 0&nbsp;RGV, da es Milch trinkt statt Raufutter
    zu fressen.</p>

    <h3>Beziehungen zwischen GV und RGV</h3>
    <ul>
      <li>1 GV Rind = 1,0 RGV</li>
      <li>1 GV Schaf/Ziege = 0,7 RGV</li>
      <li>1 GV Pferd = 0,5 RGV</li>
      <li>1 GV Zuchtschwein = 0,2 RGV</li>
      <li>1 GV sonstiges Schwein = 0,1 RGV</li>
    </ul>

    <h2>Populäre Rezeption</h2>
    <p>Der Ausdruck erlangte Popularität als vermeintliches Beispiel für
    „Amtsdeutsch“ und speziell DDR-Deutsch. In Wahrheit war und ist der Begriff
    nur für Fachberechnungen üblich, nicht als Synonym für „Rind“ oder „Kuh“ in
    der Alltagssprache. Das Wörterbuch „Sprache in der DDR“ betont, dass der
    Term niemals in die Allgemeinsprache eindrang.</p>
    """,
}
