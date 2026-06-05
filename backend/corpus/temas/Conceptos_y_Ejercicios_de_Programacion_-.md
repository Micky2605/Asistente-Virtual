# Tema: Conceptos Y Ejercicios De Programacion -, Nivel: basico, Tipo: referencia

<!-- Generado automáticamente desde PDF -->

i
Conceptos y Ejercicios de Programacio´n
Segunda edicio´n
Incluyeejerciciospararesolvereneljuezvirtual deUniversidadMayordeSanAndre´s
Jorge Humberto Tera´n Pomier

ii
M.Sc.JorgeHumbertoTera´nPomier
email:teranj@acm.org
LaPaz-Bolivia
Estetrabajoesta´licenciadobajolalicenciadeReconocimiento-Nocomercial-CompartirbajolamismalicenciaCreative
Commons3.0.
Acontinuacio´nsemuestraunresumendelalicencia.
Ustedeslibrede:Compartir,copiar,distribuirycomunicarpu´blicamentelaobraRehacer,hacerobrasderivadas
Bajolascondicionessiguientes:
Reconocimiento.Debereconocerloscre´ditosdelaobradelamaneraespecificadaporelautoroellicenciador(perono
deunamaneraquesugieraquetienesuapoyooapoyanelusoquehacerdesuobra).
Nocomercial.Nopuedeutilizarestaobraparafinescomerciales.
Compartirbajolamismalicencia.Sialteraotransformaestaobra,ogeneraunaobraderivada,so´lopuededistribuirla
obrageneradabajounalicenciaide´nticaae´sta.
Alreutilizarodistribuirlaobra,tienequedejarbienclaroloste´rminosdelalicenciadeestaobra.
Algunadelascondicionespuedenoaplicarsesiseobtieneelpermisodeltitulardelosderechosdeestaobra.
Nadaenestalicenciamenoscabaorestringelosderechosmoralesdelautor.
1oEdicio´n-Marzo2011
2◦Edicionaumentadaycorregida-Julio2019
Estaobrapuedeserdescargadagratuitamenteenformatodigitaldehttp://www.academia.edu

iii
LaPaz-Bolivia

Prefacio
La programacio´n de computadoras representa un reto, para todos los estudiantes. El problema principal al
que se enfrentara´n en su vida profesional es el de resolver problemas. Las capacidades que debe lograr
un estudiante son el poder enfrentarse a un problema desconocido y encontrar una solucio´n y finalmente
traducir e´sta solucio´n a un programa de computadora. Su vida profesional requerira´ de e´stas habilidades
permanentemente.
Enestetextosehadesarrolladolosconceptosenunordensecuencial,introduciendoproblemasquegradual-
menteaumentansudificultadenbasealosconocimientosdecap´ıtulosanteriores.Adiferenciadelostextos
cla´sicosdeprogramacio´n,ele´nfasisesta´ puestoenlosejerciciosqueelestudiantedeberesolver.Seespera
queestosejercicioslespermitanobtenerlashabilidadesrequeridasenlaprogramacio´n.Losejerciciosesta´n
pensadosparaqueelestudianteveaunaseriedeproblemasdiversosquelollevenamejorarsuscapacidades.
Losproblemaspresentadosesta´npensadosparaquesepuedarealizarunapruebaycomprobarsilasolucio´n
proveeunresultadocorrecto,verificandodiferentescasosdeprueba.Esteme´tododeverificacio´nesutilizado
ampliamente por sistemas de evaluacio´n automa´ticos. Ayuda al estudiante a detectar sus errores cuando se
someteelprogramaadiferentescasosdeprueba,dandounarespuestainstanta´neasobreloscasosdeprueba.
Losproblemasquesehanescogido,algunoshansidodesarrolladosporelautoryotrossonunarecopilacio´n
deejerciciosdeconcursosdeprogramacio´nyotrospublicadosenelinternet.Elmaterialpresentadoeneste
libropuedeutilizarselibrementeparafineseducativos,haciendomencio´ndelautor.
Paraeldesarrollodelcursonorequiereconocimientosavanzadosdematema´ticas.Solorequierelosconoci-
mientosba´sicosdegeometr´ıa,aritme´ticaya´lgebraquetodoestudiantellevo´ enelcolegio.Enlosprimeros
cap´ıtulos se plantean los ejercicios en base de estos conceptos porque en opinio´n del autor es ma´s fa´cil
programarsolucionesaproblemasdeloscualesunoconocelassoluciones.
Loscap´ıtulosdel1al4contienenunaseriedeejerciciosqueayudara´nalestudianteacomprenderlasintaxis
dellenguajeycodificarprogramas.Desdeelcap´ıtulo5losejerciciosmotivanaproblemasrealesutilizando
conceptosdellenguajedeprogramacio´n.Luegosetienenalgunostemasrelacionadosalosnu´merosprimos,
que nos llevan a pensar en la eficiencia de los programas. Se incluye un cap´ıtulo de nu´meros de Fibonacci
queayudaalconceptodeinicialmenteresolverlosproblemasantesdeponerseacodificarlassoluciones.Se
da una pequen˜a introduccio´n a la construccio´n de me´todos y procedimientos. No es el propo´sito del libro
ahondarenlaprogramacio´norientadaaobjetos.
EL libro Problemas y Ejercicios de programacio´n fue escrito pensando en los estudiantes de los primeros
cursos,pensandoenaquellosquesinexperienciapreviaquierenadentrarseenelcampodelaprogramacio´n.
Lasegundapartetemasquesonimportantesparacomenzaratrabajarconalgoritmos,conunenfoqueenla
eficiencia. Estos temas son problemas recolectados de las clases de programacio´n, para complementar los
conocimientosadquiridos.
Se comienza a resolver problemas recursivos que es un conocimiento necesario para trabajar ecuaciones
de recurrencia. Las ecuaciones de recurrencia son una forma de representar soluciones a problemas de
Programacio´nDina´mica.
v

vi
Se presentan los problemas ba´sicos para entender los fundamentos de la programacio´n dina´mica. Esta
presentacio´n se realizo´ con problemas cla´sicos. El enfoque trata de introducir los problemas mostrando en
primerainstanciaungrafodirigidoas´ıclicoqueayudeaplantearlasecuacionesderecurrenciausandomenos
laintuicio´n.
Los programas han sido desarrollados en el lenguaje de programacio´n java y se incluyen los listados para
queellectorpuedacomprenderlatraduccio´ndelpseudoco´digodelasexplicacionesaunco´digoejecutable.
LosejerciciosplanteadoseneltextopuedenresolverseyenviarsealjuezvirtualdelaUniversidadMayorde
SanAndre´squeesta´ disponibleenladireccio´nwebhttp://jv.umsa.bo/.
Esperoqueestetextopuedaayudaraestudiantesquequierenincursionarenlascompetenciasdeprograma-
cio´n,comounprimertextoparacomenzarelaprendizajedealgoritmosma´scomplicados.
Agradecimientos
Para la edicio´n de este texto se ha contado con la revisio´n y aportes de varios docentes y estudiantes de
la universidad Mayor de San Andre´s, a los que agradezco por los aportes recibidos. Va un agradecimiento
especialalLic.LucioTorricoquehatomadomuchodesutiempopararevisarestetexto.
M.Sc.JorgeTera´nPomier.

Nomenclatura utilizada en el texto
Eneldesarrollodeltextoapartirdelcapituloderecursividadsehautilizadolasiguientenomenclaturaenla
presentacio´ndelosalgoritmos.
Mo´dulo: EL operador mo´dulo se refiere a hallar el resto de una divisio´n. Hallar el resto de a/b se puede
representar como a m´od b. En el texto se ha utilizado el operador % que normalmente se utiliza en
varioslenguajesdeprogramacio´nysepresentacomoa%b.
Nomenclaturaparaestructurasrepetitivas: Enloslenguajesdeprogramacio´nlaestructurarepetitivafor
quecomu´nmentetieneelsiguienteformato:for(i=a;i¡b;i++).Estainstruccio´nnosindicaquevalores
puedetomarlavariablei.
En el transcurso del texto se ha utilizado la nomenclatura for i=(a,b). Esto significa que la variable i
tomavaloresquevandesdeahastab,sinincluirlosvaloresa,b.
Sisequiereincluirayexcluirb.Utilizamoscorchetesparaindicarqueesevalorseincluyeypare´ntesis
paralosvaloresqueseexcluyen.Porejemplofori=[a,b),significaqueitomavaloresdesdeelvalora
inclusivehastabquenoestaincluido.
Dedondeseve:
fori=(a,b) inotomalosvaloresdeayb
fori=[a,b) itomaelvalordeayeldebno
fori=[a,b] itomaelvalordeayeldeb
fori=(a,b] inotomaelvalordeaytomaeldeb
vii

´
Indice general
Prefacio V
1 Introduccio´n 1
1.1 Ellenguajeycompilador . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1
1.2 Construirycompilarunprograma . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1
1.3 Herramientasdedesarrollo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3.1 Instalacio´ndeEclipse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
1.3.2 Construiryhacercorrerunprograma . . . . . . . . . . . . . . . . . . . . . . . . 4
1.3.3 Estructuradedirectorios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
1.4 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
1.4.1 JV-1232:Holamundo! . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
1.4.2 JV-1366:ImprimirJava . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
1.4.3 JV-1423:ImprimirPotencias. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2 TiposdeDatos 15
2.1 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
2.2 Entenderlaactividaddelaprogramacio´n. . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
2.3 Reconocererroresdesintaxisydelo´gica. . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
2.4 Tiposdedatos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
2.4.1 Ubicacio´nenlamemoriadelacomputadora . . . . . . . . . . . . . . . . . . . . 19
2.4.2 Variablesyconstantes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
2.4.3 Tiposdedatosimplementadosenclases . . . . . . . . . . . . . . . . . . . . . . . 20
2.5 Caracteres . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
2.5.1 Interpretacio´ndelosdatos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
2.5.2 Salidaporpantalla . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
2.5.3 Desplieguedenu´merosconformato . . . . . . . . . . . . . . . . . . . . . . . . . 23
2.5.4 JV-1424:CodigoAscii . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
2.5.5 JV-1425:ImprimirPIEAu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
3 Operadoresaritme´ticosylecturadeteclado 29
3.1 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
3.2 Trabajandoenbinario . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
3.2.1 Eloperadordedesplazamiento . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
3.2.2 Eloperadorlo´gicoand. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
3.2.3 Eloperadorlo´gicoor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
viii

´INDICEGENERAL
ix
3.2.4 Eloperadorlo´gicoxor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
3.2.5 Aplicacio´ndemanejodebits . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32
3.3 Trabajandoconvariables . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
3.3.1 Ejemplosdeexpresiones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
3.3.2 LaclaseMath . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
3.4 Operadoresdeasignacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
3.5 Convertireltipodedatos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
3.6 Lecturadelteclado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36
3.7 Erroresderedondeo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
3.8 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
3.8.1 JV-1222:Sumade2nu´meros . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
3.8.2 JV-1223:Sumade3nu´meros . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
3.8.3 JV-1227:Divisio´nentera . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
3.8.4 JV-1230:Descomponereltiempo . . . . . . . . . . . . . . . . . . . . . . . . . . 42
3.8.5 JV-1231:Sumeunsegundo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43
3.8.6 JV-1265:MonedasBrita´nicas . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
3.8.7 JV-1370:Bits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 45
3.8.8 JV-1247:Nu´merobinarioreverso . . . . . . . . . . . . . . . . . . . . . . . . . . 46
3.8.9 JV-1429:Cambiarunbit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
3.8.10 JV-1228:Mayu´sculasyminu´sculas . . . . . . . . . . . . . . . . . . . . . . . . . 48
3.8.11 JV-1428:Distanciaentredospuntos . . . . . . . . . . . . . . . . . . . . . . . . . 49
4 Estructurasdecontrol 51
4.1 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
4.2 Agrupamientodeinstrucciones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
4.3 Estructurasdecontrolcondicionales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 52
4.3.1 Estructuradecontrolif . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 52
4.3.2 Operadorescondicionales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 52
4.3.3 Estructuradecontrolifelse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 53
4.3.4 Estructuradecontrolifelseif . . . . . . . . . . . . . . . . . . . . . . . . . . . . 54
4.3.5 Conectoreslo´gicosand,or . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 55
4.3.6 Prioridaddelosoperadores . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
4.3.7 Propiedadesyequivalencias . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
4.3.8 Estructuradecontrol? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
4.3.9 Estructuradecontrolswitch . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57
4.4 Estructurasdecontroliterativas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58
4.4.1 Ciclofor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58
4.4.2 Ciclowhile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61
4.4.3 Ciclodowhile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 62
4.4.4 Ciclosanidados . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
4.5 Lecturadesecuenciasdedatos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 64
4.6 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 68
4.6.1 JV-1224Ma´ximodedosnu´meros . . . . . . . . . . . . . . . . . . . . . . . . . . 69
4.6.2 JV-1225:Ma´ximodetresnu´meros. . . . . . . . . . . . . . . . . . . . . . . . . . 70
4.6.3 JV-1226:Temperatura . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 71

´INDICEGENERAL
x
4.6.4 JV-1372:An˜osBisiestos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 72
4.6.5 JV-1221:TresNu´meros . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 73
4.6.6 JV-1373:Clasificacio´ndeCaracteres . . . . . . . . . . . . . . . . . . . . . . . . 74
4.6.7 JV-1374:Intervalos. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 75
4.6.8 JV-1249:Primerosnu´meros . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 76
4.6.9 JV-1247:Nu´merobinarioreverso . . . . . . . . . . . . . . . . . . . . . . . . . . 77
4.6.10 JV-1248:Nu´merosarmo´nicos . . . . . . . . . . . . . . . . . . . . . . . . . . . . 78
4.6.11 JV-:1289:Lectura1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 79
4.6.12 JV-1290:Lectura2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 80
4.6.13 JV-1291:Lectura3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 81
4.6.14 JV-1292:Lectura4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 82
4.6.15 JV-1250:Validarfechas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 83
4.6.16 JV-1018:OperadoresRelacionales. . . . . . . . . . . . . . . . . . . . . . . . . . 84
4.6.17 JV-1384:Fana´ticodelrefresco . . . . . . . . . . . . . . . . . . . . . . . . . . . . 85
4.6.18 JV-1385:PuertasVaive´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 86
4.6.19 JV-1263:Adivinanzas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 88
4.6.20 JV-1266:Polinomios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 89
4.6.21 JV-1444:Paresdeunos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90
5 Cadenas 91
5.1 Definicio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 91
5.2 Recorridodelacadena . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 91
5.3 Me´todosdelaclasecadena . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 92
5.4 Lecturadelteclado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 94
5.5 ConvertirdecadenaaInteger . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 95
5.6 Manejodeexcepciones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96
5.7 Comoprocesarunal´ıneadetexto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 97
5.8 Ejemplosdeaplicacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 97
5.9 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100
5.9.1 JV-1229:CompararPalabras . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 101
5.9.2 JV-1279:CifradoCe´sar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 102
5.9.3 JV-1012:Pal´ındromeExtendido . . . . . . . . . . . . . . . . . . . . . . . . . . . 103
5.9.4 JV-1006:CadenaBailarina . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 104
5.9.5 JV-1330:RotandoCadenas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 105
5.9.6 JV-1246:Contarletras . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
5.9.7 JV-1110:Chewbacca . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107
5.9.8 JV-1066:Jakiado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108
5.9.9 JV-1375:BuscandoelOro . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
5.9.10 JV-1435:Elk-esimod´ıgito. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110
5.9.11 JV-1436:Elmayorposible . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
5.9.12 JV-1348:Esperanto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
5.9.13 TapicesdeColores . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113
5.9.14 JV-1363:Flechama´sLarga . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 114
5.9.15 JV-1364:Fa´cilSQL . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115
5.9.16 JV-1445:Quitarpuntuacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 116

´INDICEGENERAL
xi
5.9.17 JV-1446:EspejodelReloj . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 117
6 Aritme´ticaBa´sica 119
6.1 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 119
6.2 Sistemadenumeracio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 119
6.2.1 Teoremafundamentaldelanumeracio´n . . . . . . . . . . . . . . . . . . . . . . . 120
6.2.2 Composicio´nydescomposicio´ndenu´meros . . . . . . . . . . . . . . . . . . . . 121
6.2.3 Cambiodebase . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 122
6.2.4 Logaritmos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 123
6.3 SeriesSimples. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124
6.3.1 Seriearitme´tica. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124
6.3.2 Seriegeome´trica . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124
6.3.3 Propiedadesdelasumatorias . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125
6.3.4 Seriesimportantes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125
6.4 SecuenciasImportantes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125
6.4.1 Nu´merosTriangulares . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126
6.4.2 Nu´meroscuadradosocuadradosperfectos . . . . . . . . . . . . . . . . . . . . . 126
6.4.3 Nu´merosdeFibonacci . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 127
6.4.4 Nu´merosPrimos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 127
6.5 Divisibilidad. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 127
6.6 Aritme´ticamodular . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 127
6.7 Exponenciacio´nRa´pida . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129
6.8 Ma´ximocomu´ndivisor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130
6.9 M´ınimocomu´nmu´ltiplo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132
6.10 Ejemplosdeaplicacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132
6.11 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133
6.11.1 JV-1091Divisibilidad . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134
6.11.2 JV-1269Fracciones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 135
6.11.3 JV-1275CuatroD´ıgitos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 136
6.11.4 JV-1281DivisoresenOrden . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 137
6.11.5 JV-1389SumadeD´ıgitos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 138
6.11.6 JV-1395FactorialdeNOtraVez. . . . . . . . . . . . . . . . . . . . . . . . . . . 139
6.11.7 JV-1399InversoFactorial . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 140
6.11.8 JV-1412Divisibilidad-1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 141
6.11.9 JV-1415Pantalla . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 142
6.11.10 JV-1431Casisonfibos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 143
6.11.11 JV-1432:K-sumatoria . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 144
7 Arreglosunidimensionales-vectores 145
7.1 Definicio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145
7.2 Recorrido . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 146
7.3 Valoresiniciales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147
7.4 Ejemplosdeaplicaciones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147
7.5 Me´todosdisponiblesparavectores . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 152
7.6 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 152

´INDICEGENERAL
xii
7.6.1 JV-1397:DosUnos. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 153
7.6.2 JV-1214:GolfClub . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
7.6.3 JV-1294:Sumaenrango . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 156
7.6.4 JV-1402:CortandoPostes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 157
7.6.5 JV-1405:EvaluandoPromedios . . . . . . . . . . . . . . . . . . . . . . . . . . . 158
7.6.6 JV-1406:Promedios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 160
7.6.7 JV-1407:Cordillera . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 161
7.6.8 JV-1500:ArrayPal´ındrome? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 162
7.6.9 JV-1520:SucesiondeFarey . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163
8 Arreglosmultidimensionales 165
8.1 Definicio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 165
8.2 Ejercicioscla´sicos. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 166
8.3 Dimensio´ndetaman˜ovariable . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168
8.4 Arreglosdina´micos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 169
8.5 Arreglosdema´sdedosdimensiones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 172
8.6 Ejemplodeaplicacio´n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 172
8.7 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 174
8.7.1 JV-1322TablerodeAjedrez . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 174
8.7.2 JV-1323MatricesdeSumaMa´xima . . . . . . . . . . . . . . . . . . . . . . . . . 176
8.7.3 JV-1324MatricesSime´tricas. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 178
8.7.4 JV-1327Desproporcio´nDiagonal . . . . . . . . . . . . . . . . . . . . . . . . . . 179
8.7.5 JV-1362RotarCuadrados . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 181
8.7.6 JV-1453InvertirDiagonales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 183
8.7.7 JV-1525MatrizFlip . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 184
9 Me´todos,funciones,procedimientosyclases 187
9.1 Definicio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 187
9.2 Herramientasdedesarrollo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 187
9.2.1 Sintaxisparaescribirfunciones . . . . . . . . . . . . . . . . . . . . . . . . . . . 188
9.2.2 Sintaxisparaescribirprocedimientos . . . . . . . . . . . . . . . . . . . . . . . . 189
9.3 Variableslocalesyglobales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 189
9.4 Definicio´ndeme´todosenarchivosseparados . . . . . . . . . . . . . . . . . . . . . . . . . 190
9.5 Ejemplosdeaplicacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 192
9.6 Cuandohayqueusarme´todosyclases . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 197
9.7 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 198
10 Nu´merosPrimos 199
10.1 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 199
10.2 Definicio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 199
10.3 Testdeprimalidad. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 199
10.4 Generacio´ndeprimos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 201
10.5 CribadeAtkin. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 203
10.6 CribaLineal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 204
10.7 AplicacionesdelaCriba . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 205

´INDICEGENERAL
xiii
10.8 Factorizacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 206
10.9 Pruebadelaprimalidad . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 207
10.10TeoremadeFermat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 208
10.11PruebadeMiller-Rabin . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 208
10.12Nu´merosGrandes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 210
10.12.1 Ejemplo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 211
10.13LecturasparaProfundizar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 213
10.14Ejemplosdeaplicacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 213
10.15Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 218
10.15.1 JV-1033:ContandoPrimos. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 218
10.15.2 JV-1080:Ra´ızdigitalPrima . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 219
10.15.3 JV-1301:Nu´merosFeos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 221
10.15.4 JV-1366:FactorizarunNu´meroGrande . . . . . . . . . . . . . . . . . . . . . . . 222
10.15.5 JV-1337:PrimosRedondos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 223
10.15.6 JV-1347:ParesdeRuth-Aaron . . . . . . . . . . . . . . . . . . . . . . . . . . . . 224
10.15.7 JV-1636:CasiPrimos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 225
11 Nu´merosdeFibonacci 227
11.1 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 227
11.2 Programandolasecuencia . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 227
11.3 Fibonacciyeltria´ngulodePascal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 230
11.4 Propiedades . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 231
11.5 Nu´merosdePisano . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 232
11.6 Losnu´merosdeLucas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 233
11.7 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 234
11.7.1 JV-1142:FibonacciModificado . . . . . . . . . . . . . . . . . . . . . . . . . . . 234
11.7.2 JV-1342:FibonacciModular . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 235
11.7.3 JV-1343:PatronesdeFibonacci . . . . . . . . . . . . . . . . . . . . . . . . . . . 236
11.7.4 JV-1457:BaseFibonacci . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 237
11.7.5 JV-1549:FibonacciyPita´goras . . . . . . . . . . . . . . . . . . . . . . . . . . . 238
12 Algoritmosdebu´squedayclasificacio´n 239
12.1 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 239
12.2 Algoritmosdebu´squeda . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 239
12.3 Clasificacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 242
12.4 Clasificacio´nenJava . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 243
12.5 Algoritmosdeclasificacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 246
12.5.1 Me´tododelaburbuja . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 247
12.5.2 Clasificacio´nporinsercio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 248
12.5.3 Ordenacio´nporseleccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 250
12.5.4 Algoritmodeclasificacio´nra´pida . . . . . . . . . . . . . . . . . . . . . . . . . . 251
12.5.5 Algoritmoslineales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 253
12.5.6 Laboratorio . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 255
12.6 Ejemplodeaplicacio´n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 256
12.7 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 258

´INDICEGENERAL
xiv
12.7.1 JV-1029:EscogerEquipos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 258
12.7.2 JV-1031:Mediana . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 259
12.7.3 JV-1058:Ordenandonu´meros . . . . . . . . . . . . . . . . . . . . . . . . . . . . 260
12.7.4 JV-1093:IntercambiodeTrenes . . . . . . . . . . . . . . . . . . . . . . . . . . . 261
12.7.5 1333:EasySuffixArray . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 262
12.7.6 1191:SumaExacta . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 264
12.7.7 JV-1379:JuegodeNin˜os . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 265
13 Recursividad 267
13.1 Estructuradedatospila . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 267
13.2 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 267
13.3 Ca´lculodelfactorial. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 268
13.4 Invertirlosdatosdeentrada . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
13.5 Ma´ximocomu´ndivisor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 272
13.6 LasecuenciadeFibonacci . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 272
13.6.1 Recordarlosvalorescalculadosanteriormente . . . . . . . . . . . . . . . . . . . 274
13.6.2 Eliminandolarecursio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 274
13.6.3 Eliminandoelalmacenamientodelosca´lculosintermedios. . . . . . . . . . . . . 275
13.7 Coeficientesbinomiales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 275
13.7.1 Solucio´nrecursiva . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 276
13.7.2 Eliminandolarecursio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 276
13.8 Recursionesquerequierentablas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 277
13.9 Puntosatomarencuenta . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 278
13.10Generacio´ndeobjetoscombinatorios. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 279
13.10.1 Generacio´ndesecuencias . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 279
13.10.2 Generacio´ndelaspermutacionesdeunasecuencia . . . . . . . . . . . . . . . . . 280
13.10.3 Generacio´ndetodoslossubconjuntos . . . . . . . . . . . . . . . . . . . . . . . . 280
13.10.4 Hallartodoslossubconjuntosquesumenunvalor . . . . . . . . . . . . . . . . . 282
13.11Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 283
13.12Programasmencionadoseneltexto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 285
13.12.1 Ca´lculodelfactorial . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 285
13.12.2 Invertirunarchivodeentrada . . . . . . . . . . . . . . . . . . . . . . . . . . . . 285
13.12.3 Fibonaccisolucio´nrecursiva . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 286
13.12.4 Fibonaccisolucio´nconcaching . . . . . . . . . . . . . . . . . . . . . . . . . . . 286
13.12.5 Fibonaccisolucio´nnorecursiva . . . . . . . . . . . . . . . . . . . . . . . . . . . 287
13.12.6 Fibonaccisolucio´nutilizandosolodosvariables . . . . . . . . . . . . . . . . . . 287
13.12.7 Coeficientesbinomialessolucio´nrecursiva . . . . . . . . . . . . . . . . . . . . . 288
13.12.8 Coeficientesbinomialesconcaching . . . . . . . . . . . . . . . . . . . . . . . . 289
13.12.9 Coeficientesbinomialessolucio´niterativa . . . . . . . . . . . . . . . . . . . . . . 289
13.12.10 Recursio´nutilizandounatabla . . . . . . . . . . . . . . . . . . . . . . . . . . . . 290
13.12.11 Generartodaslassecuenciasde1..k . . . . . . . . . . . . . . . . . . . . . . . . . 291
13.12.12 Hallartodaslaspermutaciones. . . . . . . . . . . . . . . . . . . . . . . . . . . . 292
13.12.13 Hallartodoslossubconjuntosrecursivamente . . . . . . . . . . . . . . . . . . . . 293
13.12.14 Hallartodoslossubconjuntositerativamente . . . . . . . . . . . . . . . . . . . . 294
13.12.15 Hallartodoslossubconjuntosquesumanunvalor . . . . . . . . . . . . . . . . . 295

´INDICEGENERAL
xv
13.13EjerciciosResueltos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 296
13.13.1 Ca´lculodepotencia . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 296
13.13.2 Descomponerunnu´mero . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 296
13.13.3 Representacio´nbinariadeunnu´mero . . . . . . . . . . . . . . . . . . . . . . . . 297
14 Backtracking 299
14.1 ProblemaLaberinto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 300
14.1.1 Solucio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 300
14.1.2 Implementacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 300
14.2 Problemadelas8reinas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 301
14.2.1 Solucio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 302
14.3 Programasmencionadoseneltexto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 304
14.3.1 Hallarelcamino . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 304
14.3.2 Problemadelasreinas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 305
15 Unproblemasencillo 309
15.1 Elsubvectorma´ximo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 309
15.2 Solucio´ntrivial . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 309
15.3 Solucio´ncuadra´tica . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 310
15.4 Divideyvencera´s . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 310
15.5 Solucio´neficiente . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 311
15.6 Extendiendoelproblemaadosdimensiones . . . . . . . . . . . . . . . . . . . . . . . . . . 312
15.7 Ejercicios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 315
15.7.1 Lamejorempresa . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 315
15.7.2 Concursodetelevisio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 316
15.7.3 Lasubmatrizma´slarga . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 316
15.7.4 LimpiarBits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 317
15.7.5 CamposdeFootbal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 318
15.8 Programasmencionadoseneltexto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 320
16 Programacio´nDina´mica 325
16.1 Definicio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 325
16.2 LaProgramacio´nDina´micaylaTeor´ıadeGrafos . . . . . . . . . . . . . . . . . . . . . . . 326
16.3 Grafos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 326
16.4 GrafodirigidodelaSecuenciadeFibonacci . . . . . . . . . . . . . . . . . . . . . . . . . . 326
16.5 PagarconMonedas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 328
16.5.1 Enunciado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 328
16.5.2 Solucio´nGeneral . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 329
16.5.3 Solucio´nbasadaenunarreglounidimensional . . . . . . . . . . . . . . . . . . . 330
16.5.4 Solucio´nbasadaenunarreglo . . . . . . . . . . . . . . . . . . . . . . . . . . . . 330
16.5.5 Solucio´nbasadaenarreglobidimensional . . . . . . . . . . . . . . . . . . . . . . 332
16.5.6 Programasmencionadoseneltexto . . . . . . . . . . . . . . . . . . . . . . . . . 333
16.6 Cortedetroncos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 335
16.6.1 Enunciado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 335
16.6.2 Solucio´nutilizandoProgramacio´nDina´mica . . . . . . . . . . . . . . . . . . . . 337

´INDICEGENERAL
xvi
16.6.3 Solucio´ntop-downrecordandosolucionesanteriores . . . . . . . . . . . . . . . . 338
16.6.4 Solucio´nbottom-up . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 338
16.6.5 Reconstruyendolasolucio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 339
16.6.6 Programasmencionadoseneltexto . . . . . . . . . . . . . . . . . . . . . . . . . 340
16.7 Distanciadeedicio´n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 344
16.7.1 Enunciado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 344
16.7.2 Solucio´nconProgramacio´nDina´mica . . . . . . . . . . . . . . . . . . . . . . . . 346
16.7.3 Elgrafoquerepresentaladistanciadeedicio´n . . . . . . . . . . . . . . . . . . . 347
16.7.4 Reconstruirlasaccionesrealizadas . . . . . . . . . . . . . . . . . . . . . . . . . 348
16.7.5 Programasmencionadoseneltexto . . . . . . . . . . . . . . . . . . . . . . . . . 349
16.7.6 Solucio´nrecursivaalproblemadistanciadeedicio´n . . . . . . . . . . . . . . . . 349
16.8 Lasubsecuenciacomu´nma´sgrande . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 354
16.8.1 Enunciado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 354
16.8.2 Solucio´nporfuerzabruta . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 355
16.8.3 Solucio´nutilizandoprogramacio´ndina´mica . . . . . . . . . . . . . . . . . . . . . 355
16.8.4 Programasmencionadoseneltexto . . . . . . . . . . . . . . . . . . . . . . . . . 358
16.9 Problemadelasumadesubconjuntos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 359
16.9.1 Enunciado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 359
16.9.2 Grafoquerepresentalasolucio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . 359
16.9.3 Ecuacio´nderecurrencia . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 362
16.9.4 Solucio´niterativautilizandoProgramacio´nDina´mica . . . . . . . . . . . . . . . . 362
16.10ReconstruyendolaSolucio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 364
16.10.1 Programasmencionadoseneltexto . . . . . . . . . . . . . . . . . . . . . . . . . 365
16.11EjerciciosPropuestos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 367
16.11.1 SuperSuma . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 367
16.11.2 RecaudandoFondos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 368
16.11.3 LaSubsecuenciaascendentema´slarga . . . . . . . . . . . . . . . . . . . . . . . 370
16.11.4 Secuenciasquesubenybajan . . . . . . . . . . . . . . . . . . . . . . . . . . . . 371
16.11.5 Dulces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 373
16.11.6 Pal´ındrome . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 375
16.11.7 Computadoradecadenas. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 376
16.11.8 DistanciadeEdicio´nyProcesodeTransformacio´n . . . . . . . . . . . . . . . . . 378
16.11.9 SecuenciadeBu´squedaenunaBasedeDatosdebiolog´ıamolecular . . . . . . . . 379
A JuezVirtualdelaCarreradeInforma´tica 381
A.1 Introduccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 381
A.2 Comenzar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 381
A.3 Registrarse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 381
A.4 Ingresarconmicuentadeusuario . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 381
A.5 Env´ıodeproblemas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 381
A.6 Competencias . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 386
B Errorescomunesentiempodeejecucio´n 387
Bibliography 387

´INDICEGENERAL
xvii
I´ndicedefiguras 390
I´ndicealfabe´tico 395

1
Introduccio´n
Aprender programacio´n no es solamente conocer un lenguaje de programacio´n. Tambie´n hay que conocer
metodolog´ıaspararesolverproblemasenformaeficiente.
Enestecursodeprogramacio´nusamoscomobaseellenguajeJavaparaeldesarrollodelaprogramacio´npor
tresmotivos.Elprimeroporqueesunlenguajequehaceunaverificacio´nfuertedelosprogramasdetectando
unagranvariedaddeerrores.Segundoporqueesutilizadomayoritariamenteenlasuniversidadesycolegios
paraensen˜arprogramacio´n.Finalmenteporqueesellenguajema´sutilizadoenelmundodesdelallegadade
losdispositivosmo´vilesqueutilizanelmismo,paraeldesarrollodeaplicaciones.
Java es un lenguaje orientado a objetos que fue desarrollado por Sun Microsystems, empresa que fue
adquirida por Oracle que es la que ahora continua con el Java que creo Sun. Permite la ejecucio´n de un
mismo programa en mu´ltiples sistemas operativos, sin necesidad de recompilar el co´digo. Provee soporte
paratrabajoenred.Esfa´cildeutilizar.
Existendoscorrientesdedesarrollodellenguaje,ladeOpenJavaqueesunaplataformadeco´digoabierto
disponibleenhttp://openjdk.java.net/.LasegundacorrienteesladeOracle,quedesarrollaunaplataformade
co´digopropietario,https://www.java.com/en/download/.Enestasdoscorrientesexistenpequen˜asdiferencias
enalgunaslibrer´ıasquesevancompatibilizandopocoapoco.
1.1.
El lenguaje y compilador
Para poder programar en Java es necesario tener un compilador y un entorno de ejecucio´n denominado
ma´quinavirtual.Elcompiladorpuededescargarsedeunodelosdossitiosmencionados,
ExistendosversionesJavaStantardEditio´nyJavaEnterpriseEdition.Laversio´nquesedenominaStandard
Edition, tambie´n se conoce como Java Development Kit (JDK), es la versio´n ba´sica de Java. La versio´n
entrerpriseestapensadaparadesarrollosescalablesenservidores.
Cuandoreviselaliteraturaesposiblequetodav´ıaencuentretextosdenominadosJava1estosserefierenalas
versionesposterioresala1.2deJava.Enestaversio´nseincluyencambiosallenguaje,enloscualesmuchas
partesfuerosreescritassiguiendolafilosof´ıaorientadaaobjetos.Serecomiendaqueinstalelaversio´nSDK
dejava1.8.
1.2.
Construir y compilar un programa
Para construir un programa Java es suficiente utilizar el editor de textos del sistema operativo, o uno de su
preferencia.Lospasosaseguirsonlossiguientes:
1. Copiarelprogramaeneleditordetextos.
2. Guardar el mismo con extensio´n java. Tome en cuenta que las letras minu´sculas y mayu´sculas se
considerandiferentes.Tomeencuentaquelacodificacio´ndelarchivodebeserutf-8oansii.Siutiliza
blockdenotasenMsWindows,gedit,vi,uotroeditorenLinuxsegrabara´ enesteformato.
1

2 Cap´ıtulo1 Introduccio´n
3. CompileelprogramaconelcomandojavacNombreDelPrograma.java.Sinohayerroreselmomento
decompilarsecreara´ unarchivoconextensio´nclass.
4. ParahacercorrerelprogramauseelcomandojavaNombreDelPrograma.Notequehemosobviadola
extensio´n.
Paraejemplificarelprocesoconstruyamosunprogramaba´sicoyexpliquemoslaspartesqueloconstituyen.
1. TodoenJavaesta´ dentrodeunaclase.Unaclasesedefine
public class Nombre {
}
2. Elco´digofuenteseguardaenunarchivoascii,ydebetenerelmismonombredelaclaseylaextensio´n
.java.
3. Elcompiladorgeneraunarchivoconextensio´n.classporcadaunadelasclasesdefinidasenelarchivo
fuente.
4. Paraqueunprogramaseejecutedeformaindependienteyauto´noma,debencontenerelme´todomain().
public class Nombre {
public static void main(String[] args){
}
}
5. Veaquehemosincluidoelme´todomainenelinteriordelaclaseNombre.
6. Lapalabrapublicindicaqueelme´todoespu´blico,valedecir,visibleoaccesibleentodalaclase.
7. Lapalabrastaticindicaqueelme´todoesta´ ligadoexclusivamenteaestaclase.
8. Luegotenemosvoidquesignificaquenosedevuelveningu´nvaloralprogramaquelollamo´.Ennuestro
casoelprogramaqueinvocaaesteeselsistemaoperativo.
9. Lasinstruccionesdenuestroco´digoseingresanenelme´todomain().
10. Unainstruccio´nparamostraruntextoenpantallaes:
System.out.println();
11. Eltextoamostrarsecolocaentrecomillascomounpara´metrodelainstruccio´n
System.out.println("hola");
Elprogramaterminadoquedacomosigue:
public class Nombre {
public static void main(String[] args){
System.out.println("hola");
}
}
12. Esmuyimportanteaclararquelasletrasenmayu´sculasyminu´sculasseconsiderandiferentes.
Unadescripcio´ndelaspartesqueconstituyenunprogramasevenenlafigura1.1.

1.3 Herramientasdedesarrollo 3
Figura 1.1 EstructuradeunprogramaJava
1.3.
Herramientas de desarrollo
Existenunavariedaddeherramientasdedesarrollointegrado(ide)paraprogramasJava.Sonambientesde
edicio´nconfacilidadesparaelprogramador.Lascaracter´ısticasdeunaherramientadedesarrolloenrelacio´n
auneditordetextosconvencionalson:
1. Ma´sfa´cilalmomentodeescribirelprograma.
2. Ayudasobrelasdiferentesclasesyme´todosdellenguaje.
3. Depuracio´ndeprogramasenformasencilla.
4. Esma´sfa´cilprobarlosprogramas.
5. Esma´sfa´cilelimponernormasinstitucionales.
6. Menostiempoyesfuerzo.
7. Administracio´ndelproyecto.
ParaeldesarrolloelegimoslaherramientaEclipse.Lasrazonesparaestosonlassiguientes:
1. EsgratuitoyvieneconunalicenciaGPL.sepuededescargarde
http://www.eclipse.org/downloads/
Para utilizar el ambiente para Java debe descargar Eclipse, de 32 bits o 64 bits de acuerdo al sistema
operativoyhardwarequetenga.
2. Eclipseesunaplataformacompletadedesarrollo.Enelcursosoloutilizaremosalgunasfuncionalidades,
sinembargo,esdeseablecomenzaraprendiendoenunentornodedesarrolloprofesional.
3. Eclipsetienemuchoscomplementosquefa´cilmenteayudanaextenderelambientededesarrolloaotros
lenguajes.SepuedetrabajarconHTML,PHP,UML,etc.Ma´swinformacio´nseencuentradisponibleen
http://www.eclipse.org/.

4 Cap´ıtulo1 Introduccio´n
Figura 1.2 Especificarela´readetrabajoenEclipse
4. ExtensasayudasparaaprenderJAVA.
5. Fa´cildeaprender:
6. PuedefuncionartantoenLinux,WindowsyMac.
7. Esta´ desarrolladoenJava.
1.3.1.
Instalacio´ndeEclipse
Lainstalacio´ndeEclipseesmuysimpleseasuambientededesarrolloLinux,WindowsoMac,descarguela
herramientaycopieaundirectoriodesudisco.LuegoejecuteEclipse.Elu´nicorequisitoesqueeljavaeste´
instaladopreviamenteyaccesibledesdelal´ıneadecomando.
1.3.2.
Construiryhacercorrerunprograma
El proceso de construir un programa utilizando Eclipse es sencillo. Hay que tener en cuenta una serie de
conceptosqueseexplicanacontinuacio´n:
1. UnaveziniciadoEclipseobtendremoslapantallaquesemuestraenlafigura1.2.Elworkspaceesela´rea
detrabajo.Estosignificaeldirectoriodondesecrearansusproyectosyprogramas.Nosmuestralaruta
deldirectoriodondeesta´.Aestapantallapodemosllegartambie´nconlaopcio´nswitchworkspaceque
seencuentraenelmenu´ file.Sideseahacerunacopiaderespaldodetodossusproyectosessuficiente
copiarestedirectorio.
2. CuandoseiniciaporprimeravezEclipsesepresentara´ unapantalladebienvenidaqueproveeinforma-
cio´n y ayuda para su uso (figura 1.3). Para salir de esta pantalla se marca la X que esta´ al lado de la
pestan˜aquediceWelcome.Estapantallaaparecera´ sololaprimeravez.
3. Cerrando la pantalla de bienvenida se obtiene el ambiente de trabajo que se muestra en la figura 1.4.
Estapantallatienevariaspartes:
La ventana que dice Package. Esta seccio´n nos muestra los proyectos y programas que vamos
creando.
LaventanaOutlinenosmuestralosme´todosdenuestroprograma.

1.3 Herramientasdedesarrollo 5
Figura 1.3 PantalladebienvenidadeEclipse
Laparteinferiorcuandoejecutemoselprogramanosmostrara´ laconsola.Tambie´nsemuestrala
documentacio´nJavadoc,Problemasydeclaraciones.
Alcentroseveunespaciodondeseescribira´ elco´digodelprograma.
4. Para empezar a crear un programa el primer paso es crear un proyecto. Dentro del proyecto estara´n
todoslosprogramasdelmismo.Desdelapestan˜aFileescogemosnew java Projectyobtenemos
→
lapantalladelafigura1.5.IngresamoselnombredelproyectoyescogemosFinish.Enestemomento
podemoscambiarvariosaspectosdelproyecto,comoser,laversio´ndejavaqueseutilizara´.Unaspecto
muyimportantequehayqueresaltaresquesicreaunproyectoquenoesdejavanopodra´ ejecutarun
programajava.
5. Unavezquehacreadounproyecto,esnecesariocrearunarchivoquecontendra´suprograma.Eneclipse
sedenominacrearunaclase.Paraestocolocamoselcursorderato´nenelnombredelproyectoconel
boto´nderechodelrato´nentramosalmenu´.Escogemosnew class.Obteniendolapantalladelafigura
→
1.6.Aqu´ıingresamoselnombredelprogramayescogemoslaopcio´npublicstaticvoidmain(String[]
args)paraindicarqueesunprogramaejecutable.Obteniendolapantalladelafigura1.7
6. En esta pantalla ya vemos un programa con una clase que tiene el mismo nombre del archivo, y un
me´todoprincipalqueesdondeseintroducira´nlasinstrucciones.Lasl´ıneas
/**
* @param args
*/
Esdondecolocamosloscomentariosgeneralesdelprograma,talescomopara´metros,fecha,autor.Todos
losbloquesdecomentarios(mu´ltiplesl´ıneas)comienzancon/ yterminancon /.
∗ ∗

6 Cap´ıtulo1 Introduccio´n
Figura 1.4 EntornodetrabajodeEclipse

1.3 Herramientasdedesarrollo 7
Figura 1.5 Opcionesparacrearunproyecto

8 Cap´ıtulo1 Introduccio´n
Figura 1.6 Opcionesparacrearunaclase
Figura 1.7 Plantilladeprogramainicial

1.3 Herramientasdedesarrollo 9
Figura 1.8 Programaparamostraruntexto
Loscomentariosquecomienzancon@soninstruccionesqueelprogramajavadocutilizaparagenerar
la documentacio´n. En este caso @param args indica que se pueden pasar valores desde la l´ınea de
comando.Estonoseprocesasolosirveparadocumentar.
7. Cuandouncomentarioseponeenunasolal´ınea,noesunconjuntodel´ıneas,seutiliza//.Elcomentario
//TODOAuto-generatedmethodstubsolodicequeesuncomentarioautogenerado.Aqu´ıdescribimos
quehaceelprograma.
8. Acontinuacio´npodemosescribirlasinstruccionesqueseejecutara´n.Enelejemplopusimos
System.out.println("Hola");
queespecificaquequeremosmostrarlapalabra”Hola”porpantalla.
9. Antesdeejecutarelprogramaveaelmismofinalizado(figura1.8).Paraejecutarelmismo,conelboto´n
derechodelrato´nenelnombredelprogramaescogemosRunas JavaAplication.Ahoraveremos
→
lasalidadelprogramaenunaventanaquesellamaConsole.
Sienalgu´ncasonotenemoslaconsolavisiblevamosaWindow Show view Console.
→ →
1.3.3.
Estructuradedirectorios
Cuandocreamosunproyectoyunprogramajavaobtenemoslasiguienteestructuradedirectorios:
Enela´readetrabajo(workspace)unacarpetaconelnombredelproyecto.
Enelinteriordelacarpetaconelnombredeproyectodoscarpetasbinysrc.

10 Cap´ıtulo1 Introduccio´n
Figura 1.9 Salidadelprograma
Enlacarpetabinlosprogramascompiladosconlaextensio´n.class.
Enlacarpetasrclosprogramasfuentesquetienenlaextensio´n.java.
Al recorrer las carpetas con el explorador de proyecto podremos ver esta estructura, as´ı como, recorriendo
lascarpetasdesdelal´ıneadecomando.
1.4.
Ejercicios
1. InstalarelcompiladorJava.
2. InstalarelEditorEclipse.
3. EscribirunprogramaquemuestresunombreutilizandoEclipse.
4. Busqueenque´ lugaresta´ eldirectorioworkspace.
5. Describalosdirectorioscreadosenelproyecto.
6. Compileyhagacorrerelprogramadesdelal´ıneadecomando.
7. CompileyhagacorrerelprogramadesdeEclipse.
El juez virtual que contiene los ejercicios que deben realizarse esta´ en la direccio´n web http://jv.umsa.bo.
Losproblemaspresentadosesta´ndescritos,primeroconelnu´merodeproblemadeljuezvirtualseguidodel
nombreasignado.

1.4 Ejercicios 11
1.4.1.
JV-1232:Holamundo!
EscribaunproblemaqueescribaunalA˜neaconelmensaje”Holamundo!”
Entrada
Nohayentrada,elprogramanoleenada.
Salida
EscribaunalA˜neaconeltextosolicitado
Ejemplosdeentrada Ejemplosdesalida
Hola mundo!

12 Cap´ıtulo1 Introduccio´n
1.4.2.
JV-1366:ImprimirJava
Elproblemaconsisteenescribirunprogramaqueustilizandosolamentelainstruccio´n
System.out.println()
Escribaeltextomostradoenelejemplo.
Entrada
Nohaydatos
Salida
Escribaloquesemuestraenelejemplo
Ejemplos de entrada
Ejemplos de salida
J A V V A
J A A V V A A
J J AAAAA V V AAAAA
JJJJ A A V A A

1.4 Ejercicios 13
1.4.3.
JV-1423:ImprimirPotencias
Elproblemaconsisteenescribirunprogramaqueutilizandosolamentelainstruccio´n
System.out.println();
Paraimprimirunnu´meroelevadoalcuadradoessuficienteimprimirelnu´meromultiplicadoporsimismo.
Porejemplo
System.out.println(3*3);
Escriba el texto mostrado en el ejemplo. Entre cada columna se debe imprimir un tabulador. Esto se hace
imprimiendo”⁀”.
Entrada
Noexistendatosdeentrada
Salida
Laprimeracolumnaesunnu´merolasegundacolumnaeselnu´meroalcuadrado,yeltercerelelnu´meroal
cubo.Cadacolumnavieneseparadaporuntabulador.
Ejemplosdeentrada Ejemplosdesalida
1 1 1
2 4 8
3 9 27
4 16 64

2
Tipos de Datos
2.1.
Introduccio´n
Seguramente usted ha utilizado una computadora para realizar una serie de tareas. Y son muy buenas para
lastareasrepetitivas.Puederealizarlasmismasunayotravezsincansarse.
Un equipo debe ser programado para realizar tareas. Diferentes tareas requieren diferentes programas. Por
ejemploparaquesepuedaescribirunprogramaprimerohatenidoqueconstruirseuneditorquenospermite
introducirelco´digoyguardarloenunarchivo.
Las computadoras solo ejecutan un conjunto de operaciones ba´sicas muy ra´pidamente. Con este conjunto
ba´sicoesqueseconstruyeronlosprogramasquenospermitenposteriormentehacertareasma´scomplejas.
Lasinstruccionesba´sicaspuedenobtenerdatosdeunlugardelamemoria,sumardosnu´meros,guardaren
lamemoria,sielvaloresnegativocontinuarenotrainstruccio´n.
Paraconstruirlosprogramasqueseusanhoy,taleselcasodeJava,enbasedeestasinstruccionesba´sicasse
crearonlenguajesconmuchasma´sinstruccionesparahacerlatareadeprogramacio´nma´ssencilla.
Unprogramadeunacomputadoraesunasecuenciadeinstruccionesnecesariaspararealizarunatarea.
2.2.
Entender la actividad de la programacio´n
Laactividaddelaprogramacio´nconsisteenescribiralgoritmospararesolverproblemasotareas.
Porestoesnecesariodefinirconprecisio´nqueentendemosporalgoritmo.
Un algoritmo es una secuencia de pasos que tiene un inicio y un final. Quiere decir que finaliza en algu´n
momento.Lospasosdebenserprecisos.
PorejemplosiqueremosguardarenBlasumadeA+2elprogramapodr´ıasercomosigue:
1. CondicionesinicialesAtieneunvalor,elvalordeBnonosinteresa-
2. ObtenerelvalordeA.
3. Sumar2.
4. GuardarelresultadoenB.
5. CondicionesfinalesBcontieneelvalordeA+2.
Analizando el ejemplo podemos ver que las instrucciones son precisas y el orden en el que se ejecutan es
importante.Sicambiamoselordenseguroqueelresultadosera´ diferente.
Enlosalgoritmosnosepermitenvaloresnocuantificadosclaramente.Porejemplounalgoritmopararealizar
unarecetadecocinapodr´ıaser:
1. Poner1tazadeharina.
2. Agregarunatazadeleche.
15

16 Cap´ıtulo2 TiposdeDatos
3. Agregarunhuevo.
4. Ponerunacucharilladesal.
5. Mezclar.
6. Horneara220grados.
Enesteejemplolasecuenciaesprecisa.Siporejemplosiespecificamossalalgusto,dejadeserunalgoritmo
dadoqueelconceptoalgustonoesunvalorpreciso.
Otro caso en que una secuencia deja de ser un algoritmo es cuando despue´s de una cantidad de pasos no
termina
1. Inicio.
2. AsignaraN elvalorde100.
3. RepetirhastaqueN mayorque256.
4. AsignaraN elvalorN/2.
5. Finderepetir.
6. Findelalgoritmo.
Claramente se ve que el algoritmo no termina puesto que cada vez vamos reduciendo el valor de N en
lugardequevayacreciendo.Au´ncuandosehadefinidouninicioyunfinal,elalgoritmonotermina,estara´
ejecutandocontinuamente.
Como dijimos los algoritmos son secuencia de pasos, no importando el lenguaje que se utiliza, o como se
expreso´ el mismo. En el curso expresaremos los algoritmos en lenguaje Java. Muchas veces usamos una
mezcladelenguajeespan˜olconJavaparaexplicarunatarea,estosedenominapseudolenguaje.
El conocimiento de un problema puede ser expresado de forma declarativa o imperativa. El conocimiento
declarativo expresa hechos conocidos que explican el problema, por ejemplo la ra´ız cuadrada de x es un
nu´meroytalquey yesx.Elconocimientoimperativoeslarecetaconlacualobtenemoselresultado.Por
∗
ejemploparaobtenerlara´ızcuadrada,podemoshacercomosigue:adivinarunnu´merogquesuponemoses
lara´ızcuadradadex.Luegosig gesta´pro´ximoaxyatenemoslarespuesta.Enotrocasohallarelpromedio
∗
dex/gyg.Repetirhastaquehallemoselresultado.
Comoseveelconocimientoimperativoeselalgoritmoorecetapararesolverunproblema.Elprocesodela
programacio´nosolucio´ndeunproblemaconsisteenconvertirelconocimientodeclarativoenimperativo.
2.3.
Reconocer errores de sintaxis y de l´ogica
Cuando escribimos un programa existen dos tipos de errores, los de sintaxis y los de lo´gica. Los errores
de sintaxis son aquellos en los que existen errores en la construccio´n de las instrucciones. Por ejemplo: la
carenciadeunpuntoycomaalfinaldeunainstruccio´n,unapalabraquedebecomenzarconmayu´sculasy
seescribio´ conminu´sculas,unerrorortogra´fico,etc.
Estetipodeerroresesdetectadoporelcompiladorcuandocompilamoselprograma.Elentornodedesarrollo
Eclipselomarcacomounerrorortogra´fico.Paraejecutarunprogramanopuedenexistirerroresdeestetipo.
Los errores de lo´gica son ma´s dif´ıciles de descubrir dado que el compilador no puede detectarlos. Estos
erroresseproducencuandoelprogramanohaceloquedeseamos.Porejemplosupongamosquequeremos

2.4 Tiposdedatos 17
contarelnu´merodenu´merosquehayenunasecuenciayhemosrealizadolasumadelosnu´meros,claramente
esunerrordelo´gica.
2.4.
Tipos de datos
CadavalorqueutilizamosenJavatieneuntipo.Porejemplo”Hola”esdetipocadena,unnu´meropuedeser
detipoentero.OtroejemploesSystem.outquetieneuntipoPrintStream,.
¿Comodefinimosdatosenunprograma?ParadefinirundatolasintaxisqueseutilizaenJavaes:
Nombretipo nombreVariable = valor;
Losnombresseconstruyenbajolassiguientesrestricciones:
1. Comienzanconunaletramayu´sculaominu´scula.
2. Puedencontenerletrasynu´meros.
3. Tambie´npuedeincluirels´ımbologuio´nbajo( )oels´ımbolodolar($).
4. Nosepermitenespacios.
Algunos nombres va´lidos son nombre, Caso 1, cedulaIdentidad. Por convencio´n de los nombres deben
comenzarconunaletraminu´scula.
El signo = se denomina operador de asignacio´n y se utiliza para cambiar el valor de una variable. En el
ejemplonombreVariablecambiasucontenidoconelcontenidodevalor.
Haydostiposdedatos,losdelnu´cleodellenguajedenominadostiposprimitivosoba´sicosylosimplemen-
tadosenclases.Lostiposba´sicosson:
Tipo Descripcio´n Taman˜o
int Nu´merosenterosenelrango-2,147,483,648a2,147,483,647 4bytes
byte Descripcio´ndeunnu´meroentre-128a127 1byte
short Unenteroenelrangode-32768a32767 2bytes
long Un entero en el rango de -9,223,372,036,854,775,808 a 8bytes
9,223,372,036,854,775,807
double Nu´mero de precisio´n doble de punto flotante en el rango de 10308 8bytes
±
con15d´ıgitosdecimales
float Nu´mero de precisio´n simple de punto flotante en el rango de 1038 4bytes
±
con7d´ıgitosdecimales
char CaracteresenformatoUnicode 2bytes
boolean Unvalorquerepresentaverdaderoofalso 1bit
LoscaracteresdelatablaAsciinormalmenteserepresentanenunbyte,sinembargo,parapoderrepresentar
caracteresendiferenteslenguajes(espan˜ol,ingle´s,a´rabe,etc.),seutilizaunanormadenominadaUnicode.
Unbyterepresenta8bitsosea8d´ıgitosbinarios.Unnu´meroenterode4bytesutilizaunbitparaelsigno
y 31 para almacenar un nu´mero. De esta consideracio´n se deduce que el nu´mero mas grande que se puede
almacenares231 1=2,147,483,647.
−
Paradefinirlosvaloresnume´ricospodemosutilizarunadelassiguientessintaxis.

18 Cap´ıtulo2 TiposdeDatos
tiponombre;
tiponombre=valor;
Veaquecadainstruccio´nterminaconunpuntoycoma.Porejemplo:
int i;
Esto permite definir una variable de nombre i de tipo entero que no tiene un valor inicial. En este caso el
valorinicialesnull;
Sidefinimos:
int i=3;
Significaqueestamosdefiniendounavariabledenombreiconvalorinicial3
Enelcasodelasvariablesdepuntoflotanteesnecesarioponerunpuntodecimalparaindicarquelosvalores
sondeltipocondecimales.Porejemplo:
double f=10.0;
No podemos colocar solo 10 porque este es un nu´mero entero y es necesario que los tipos igualen en toda
asignacio´n.
2.4.0.1. Erroresdedesborde
Cuandorealizamosunaoperacio´nconunavariable,yexcedemoselvalorma´ximoquepodemosalmacenar,
se produce un desborde. Supongamos que en una variable de tipo short tenemos almacenado el nu´mero
32767. Si agregamos 1 a e´sta, no obtendremos 32768, el resultado es -32768 porque hemos excedido el
nu´meroma´ximoquepodemosalmacenarenestetipodevariable.
Para entender e´sto, vemos que pasa, convirtiendo e´sto a nu´meros binarios. Si al valor 32767 = 01111111,
sumamosunolarespuestaes10000000queenlarepresentacio´ndelacomputadoraequivalea 32768
−
El desborde lo identificamos cuando al realizar una operacio´n el resultado es incorrecto. Por ejemplo si
esperamosunresultadopositivoyobtenemosunresultadonegativo.
2.4.0.2. Erroresderedondeo
Cuando representamos un nu´mero en notacio´n de punto flotante, el resultado se expresa de la forma
enteros.decimalesEexponente.Porejemplo5,6666664E7significa5,6666664x107.Conestarepresenta-
cio´nlasconversionesnosonexactas.Porejemplo10/3es3,3333333333333333sinembargoenlacompu-
tadoranosda3,3333333333333335.Estopodemosprobarconelsiguienteco´digo:
double a = 10.0/3;
System.out.println(a);
Debidoaestoserroresqueseproducenhayquetenermuchocuidadocomosemanejanlosnu´merosdepunto
flotantesparanoobtenerresultadoserro´neos.Estoesprincipalmentecr´ıticoenca´lculosfinancierosdondeno
sepermitenerroresporlaprecisio´ndelarepresentacio´ndelosnu´merosenlacomputadora.

2.4 Tiposdedatos 19
2.4.1.
Ubicacio´nenlamemoriadelacomputadora
Todaslasvariablessealmacenanenlamemoriadelacomputadoraenformasecuencial.Estoquieresdecir
unoacontinuacio´ndelotro.
Cuandotenemosunadefinicio´n,porejemplo,inta=1234;elcontenidodelavariableaes1234.Elnombre
a representa la direccio´n de memoria donde esta´ ubicado. En este caso donde comienzan los 4 bytes de la
variablea.
Figura 2.1 Direccionamientodelasvariablesenlamemoria
Enlafigura2.1podemos ver queelnombredeuna variableba´sicaesunapuntador asucontenido, quese
almacenaenlacantidaddebytesquecorrespondealtipodelavariable.
Cuandoeltiponocorrespondeaunoba´sico,elnombredelavariablenoapuntaalcontenido.Consideremos
comoejemplounacadena.Unacadenadecaracterespuedetenercualquierlongitud.Porestonoesposible,
queelnombreapuntealcontenido.Loquesehaceesqueelnombreapunteaunlugar,dondeseencuentra
ladireccio´ndememoriadondeesta´ lacadena.
Lo que decimos es que la variable es un puntero a la direccio´n de memoria donde esta´ el contenido. Si
hacemos una operacio´n con e´sta variable, por ejemplo sumar 1, se estar´ıa cambiando la direccio´n del
contenido. Para evitar e´sto todas las operacio´n sobre variables que no corresponden a los tipos ba´sico se
realizanconme´todos.
2.4.2.
Variablesyconstantes
Se pueden definir dos tipos de datos, los variables y los constantes. Variables son aquellos que pueden
cambiar su valor durante la ejecucio´n del programa. Constantes son aquellos que no pueden cambiar su
valordurantelaejecucio´ndelprograma.
Lasvariablessedefinencomovimosenladefinicio´ndevariables.Simplementesecolocaeltipoyelnombre
delamisma.
Paradefinirunvalorconstanteporejemplo
double PI=3.1416;
puederealizarsecomounavariablenormal.Estadefinicio´nnopermitir´ıaevitarquecambiemoselvalorde
PI.Sialteramoselvalorporunerrordelo´gicasera´dif´ıcildehallarelmismo.Paraespecificaralcompilador
quenosepuedemodificarelvalorutilizamoslapalabrafinalenladefinicio´nquedando:
final double PI=3.1416;

20 Cap´ıtulo2 TiposdeDatos
Ahora,sitratamosdemodificarestavariableobtendremosunerrordecompilacio´n.
2.4.3.
Tiposdedatosimplementadosenclases
Para los tipos de datos ba´sicos existen clases que aportan una variedad de me´todos para muchas tareas
habituales,estaclasesson:
Tipo Descripcio´n
Integer Clasequedefinenu´merosdetipoint
Byte Clasequedefinenu´merosdetipobyte
Short Claseparadefinirdatosdetiposhort
Long Claseparadefinirdatosdetipolong
Double Claseparadefinirdatosdetipodouble
Float Claseparadefinirdatosdetipofloat
Boolean Claseparadefinirdatosdetipoboolean
Vea que el tipo comienza con letra mayu´scula. Por convencio´n todas las clases comienzan con un letra
mayu´scula.
El propo´sito de estos tipos como dijimos es acceder a sus me´todos. Para acceder a un me´todo se coloca el
nombredelavariableunpuntoyelnombredelme´todo.DefinamosunavariabledetipoInteger
Integer entero=5;
Ahorasisedeseaconocercuantosbitstienelavariableenteroutilizamoselme´todoSIZE.Elco´digosiguiente
nospermitecomprobarqueelnu´merodebitsdeunavariabledetipoentero,es32.
Integer entero=5;
System.out.println(Integer.SIZE);
Cadaclaseusadaparadefinirdatostienesuspropiosme´todos.Paraverlalistademe´todosutilizandoeleditor
Eclipseescribimoselnombredelavariable,punto,yobtenemosunalistademe´todosdeloscualespodemos
escogerelquenecesitamos.UnapartedelaayudaparaIntegersemuestra:
Entrelosme´todosma´scomunestenemos:

2.5 Caracteres 21
Tipo Descripcio´n
toString() Convertirunenteroaunacadena
MAX VALUE Elvalorma´ximoquepuedealmacenar
MIN VALUE Elvalorm´ınimoquepuedealmacenar
reverse(intvalue) Invertirlosbitsdelnu´mero
toBinaryString(intvalue) Convertiraunacadenaenbinario
toHexString(intvalue) Convertiraunacadenaenhexadecimal
toOctalString(intvalue) Convertiraunacadenaenoctal
Es necesario aclarar algunos aspectos sobre como han sido construidos los nombres de los me´todos de
acuerdoalasconvencionesdelJava:
1. Losme´todoscomienzanconunaletraminu´scula
2. Cuandotienenma´sdedosnombreselsegundonombrecomienzaconunaletramayu´scula,porejemplo
toString()
3. Los pare´ntesis significan que es un me´todo y puede o no tener para´metros. Por ejemplo toString() no
tiene para´metros. En cambio toBinaryString(int value) recibe un para´metro que es un valor entero y
devuelvesuequivalenteenbinario.Loqueespecificaelme´todo,esqueelpara´metroesunvalordetipo
int;
4. Cuandoelnombreesta´ todoenletrasmayu´sculassignificaqueesunvalorconstante.
Porejemplosiqueremosmostrarelequivalentedelnu´mero12345enbinarioelco´digoser´ıaelsiguiente:
System.out.println(Integer.toBinaryString(12345));
2.5.
Caracteres
Como habra´ notado no existe una clase Char, el tipo de datos es char y no tiene me´todos. Los caracteres
correspondenaloscaracteresdelatablaascii.Mostramosalgunosdeloscaracteresdelatabla:
0 1 2 3 4 5 6 7 8 9
4 ( ) * + , - . 0 1
5 2 3 4 5 6 7 8 9 : ;
6 ¡ = ¿ ? @ A B C D E
7 F G H I J K L M N O
8 P Q R S T U V W X Y
9 Z [ / ] ˆ ‘ a b c
10 d e f g h i j k l m
11 n o p q r s t u v
Loscaracteresesta´nacomodadoscorrelativamente,sivemoselcara´cter0esnu´mero48elcara´cter1esel49
yas´ısucesivamente.Sivemoslasletrasmayu´sculascomienzanenel65hastael90.
Paradefiniruncara´ctertenemosdosopciones:
Asignamos a la variable el valor nume´rico del caracter. Por ejemplo para definir la letra A podemos
escribir
char letraA=65;

22 Cap´ıtulo2 TiposdeDatos
sinoconocemoselvalorasciidelcara´cterpodemosescribirelmismoentreapo´strofes.Paradefinirla
mismaletraAescribimos
char letraA=’A’;
2.5.1.
Interpretacio´ndelosdatos
Cuando escribimos un nu´mero e´ste puede representar tanto un cara´cter como un nu´mero. ¿Co´mo sabe el
compiladorsiesunnu´meroouncaracter?
El compilador no puede determinar esto. Uno debe decir que es lo que representa. Para esto se utiliza un
conceptoqueenJavasedenominacast.Lasintaxisconsisteencolocareltipoentrepare´ntesisdelantedela
variable.
Porejemplosiqueremosasignarelcaracter80deunavariableenteraaunavariablecaracterdebemoshacer
uncast.Enunaasignacio´nambosladosdebenserdelmismotipo.Unejemploes:
int i=80;
char c=(char)i;
Lomismoocurrecontodoslostiposdevariables,porejemploparaasignarunavariableintaunalong
int i=80;
long l=(long)i;
2.5.2.
Salidaporpantalla
ParamostrarlosdatosporpantallaseutilizalaclaseSystem.out conelme´todoprint.Estaclasesolopuede
mostrarsecuenciasdecaracteresenlapantalla.Cuandoimprimimosunnu´meroprimeroseconvierteenuna
cadenadecaracteresyluegoseimprime.Porejemplositenemosinti=97ydeseamosimprimirelvalorde
iprimerosedebeimprimirelcara´cter9luegoel7paraquesemuestreelnu´mero97.Siseenv´ıadirectamente
el97semostrara´ porpantallalaa.
Elco´digoeselsiguiente:
int i=97;
System.out.print(i);
Ahora,siqueremosqueenlugarde97seimprimalaletraahacemosuncast,elco´digoeselsiguiente:
int i=97;
System.out.print((char)i);
Paraimprimiruntexto,secolocaelmismoentrecomillas.
System.out.print("hola");
Sisequiereimprimirtextos,ynu´merosdebeconcatenarambos.Estosehaceconels´ımbolo+.Porejemplo
int i=123;
System.out.print("El valor de i es "+i);

2.5 Caracteres 23
En el ejemplo tenemos una cadena y luego i es convertido a cadena con el me´todo toString(), dando un
resultadoqueesunacadena.Sicodifica
int i=123;
System.out.print(i+" es el valor de i");
Se producira´ un error de sintaxis. Solo se pueden concatenar cadenas. La instruccio´n trata de concatenar
un entero con una cadena. Para eliminar el problema colocaremos una cadena al principio. Esta cadena de
longitudcero,porquenoencierranada,sedenominacadenadevalornull.Laformacorrectadecodificares:
int i=123;
System.out.print(""+i+" es el valor de i");
2.5.2.1. Caracteresespeciales
Existenalgunoscaracteresespecialesqueson:
Cara´cter Descripcio´n
t El cara´cter de tabulacio´n, que se denomina tab. En la tabla ascii es el
\
cara´cter9
r Retornodecarro,Significavolveralprincipiodelal´ınea,eselcara´cter
\
13.Estelodenominamoscr
f Avancedel´ınea,eselcara´cter12,denominadolf
\
CuandousamosSystem.out.printlosresultados,semuestranenunal´ıneadelapantallaperonoseavanzaa
lasiguientel´ınea.Siqueremosqueloscaracteressiguientescontienenenlapro´ximal´ıneadebemosindicar
estoconloscaracteresespeciales.
Dependiendo del sistema operativo hay diferencias. En Windows de utiliza cr y lf para avanzar una l´ınea
yregresaralprincipio.EnLinuxessuficientelf.EnMaccr.Paraevitaresteproblemapodemosutilizarla
instruccio´n System.out.println. El me´todo println indica que una vez completada la instruccio´n se imprima
loscaracteresnecesariosparaavanzarunal´ıneaeiralcomienzo.
Si deseamos incluir estos caracteres en una cadena solo lo incluimos en medio del texto. La instruccio´n
System.out.print(”que r dice”) hara´ que se imprima que en una l´ınea y dice al principio de la siguiente
\
l´ınea.
Como vimos el cara´cter indica que a continuacio´n hay un caracter de control. Si queremos imprimir el
\
cara´cter entoncesdebemoscolocardos .
\ \\
2.5.3.
Desplieguedenu´merosconformato
Consideremoselsiguienteco´digo:
double total = 35.50;
System.out.println("Total ="+total);
AlverlarespuestavemosqueelresultadoesTotal = 35,5.Bienau´ncuandorepresentaelmismonu´mero
lasalidapresentaunsolodecimal.Elformatodesalidaeliminaloscerosdelaizquierdaylosdeladerecha
despue´sdelpuntodecimal.

24 Cap´ıtulo2 TiposdeDatos
Paraimprimirvaloresnume´ricosconunformatoespec´ıficoseutilizalainstruccio´nSystem.out.printf()que
tienelasiguientesintaxis:
System.out.printf("formato", variable);
Enformatoseescribenlostextosylascaracter´ısticasdeformatodelavariablequequeremosimprimir.Por
ejemplo para imprimir Total = 35.50 en el campo de formato escribimos ”Total%5.2f”. Esto significa que
imprimiremoslapalabraTotalseguidadeunespacioluegovieneunavariabledepuntoflotantedetaman˜o
fijode5caracteresdeloscuales2sondecimales.Paraelejemplolainstruccio´nes:
System.out.printf("Total %5.2f",total);
Losformatosma´scomunessemuestranenlasiguientetabla:
Co´digo Descripcio´n Ejemplo
d Decimal 123
x Enterohexadecimal 4B
o Enterooctal 12
f Puntoflotante 35.50
e Puntoflotanteconexponente 1.25e+2
s Unacadena Hola
n Findel´ıneaindependientedelsistemaoperativo
- Alineacio´nalaizquierda 1.23seguidodeespacios
0 Mostrarloscerosdelaizquierda 0012
+ Mostrarelsigno+enlosnu´meros +123
( Losnu´merosnegativossemuestranentrepare´nte- (123)
sis
, Mostrarseparadoresdemiles 1,234
Veamosunosejemplos:
Formato Salida
System.out.printf(”%x”,1234) 4d2
System.out.printf(”%6.2f%6.2f”,12.12,25.45”) 12,1225,45
System.out.printf(”%+d”,-1234) -1234
System.out.printf(”%(d”,-1234) (1234)
System.out.printf(”%,d”,1234) 1,234
System.out.printf(”%06d”,1234) 001234

2.5 Caracteres 25
2.5.4.
JV-1424:CodigoAscii
El siguiente ejercicio es para conocer los co´digos ascii ma´s de cerca. Se le pide imprimir varios nu´meros
cadaunoenunal´ınea.Paraesteejercicioesnecesariorecordarlosiguiente:
Un caracter es un nu´mero entero. Para indicar al compilador que entienda el nu´mero como caracter debe
utilizarcasting.Estoescolocarantesdelnu´meroentrepare´ntesislapalabrachar.Porejemplo:
(char)64
Delamismaformaparaqueuncaracterseentiendacomonu´merosecoloca(int).Porejemplo
(int)’a’
Enunciado:
Imprimaelco´digoasciidelosnu´meros0,1,2,3,4,5,6,7,8,9separadosporespacio.
Imprimaladiferencia(distancia)entreelasciidelaletraAmayu´sculaalaZmayu´scula.
Imprimaco´digoasciidelespacio.
Imprimaelco´digoasciidelcaracter@(arroba)
Imprimaelcaractercuyoco´digoasciiesel99
Imprimaelcaractercuyoco´digoesel64
Entrada
Noexistendatosdeentrada
Salida
Imprima en una l´ınea cada una de las l´ıneas especificadas en el enunciado. EL ejemplo de salida muestra
sololaprimeral´ıneadedelasalida.
Ejemplosdeentrada Ejemplosdesalida
48 49 50 51 52 53 54 55 56 57

26 Cap´ıtulo2 TiposdeDatos
2.5.5.
JV-1425:ImprimirPIEAu
Elnu´meroπ(pi)eslarelacio´nentrelalongituddeunacircunferenciaysudia´metro,engeometr´ıaeuclidiana.
Esunnu´meroirracionalyunadelasconstantesmatema´ticasma´simportantes.Seempleafrecuentementeen
matema´ticas,f´ısicaeingenier´ıa.Elvalornume´ricode?,truncadoasusprimerascifras,eselsiguiente:
π 3,14159265358979323846 ...
≈
Laconstantematema´ticaeesunodelosma´simportantesnu´merosrealesqueapareceendiversasa´reasdela
matema´tica.Esaproximadamenteiguala2,71828yserelacionaconmuchosinteresantesresultados,como
serlabasedeloslogaritmosnaturalesysuaparicio´nenelestudiodelintere´scompuesto.
Elvalordeetruncadoasusprimerascifrasdecimaleseselsiguiente:
e 2,71828182845904523536...
≈
Elnu´meroa´ureo(tambie´nllamadonu´merodeoro,razo´nextremaymedia,razo´na´urea,razo´ndorada,media
a´urea,proporcio´na´ureaydivinaproporcio´n)esunnu´meroirracional,representadoporlaletragriegaφ(phi)
(enminu´scula)oΦ(Phi)(enmayu´scula)enhonoralescultorgriegoFidias.
Laecuacio´nseexpresadelasiguientemanera:
1+√5
φ= 1,61803398874988...
2 ≈
Entrada
Noexistendatosdeentrada.
Salida
Imprimaecon2,3,5,7,11y13decimalesdeprecisio´ncadaunaenunal´ınea.
Imprimaunsaltodel´ınea.
ImprimaPIcon2,6,10y14decimalesdeprecisio´ncadaunaenunal´ınea.
Imprimaunsaltodel´ınea.
Imprimirelnu´meroa´ureocon15decimalesdeprecisio´nenunal´ınea.
ParaesteproblemautiliceSystem.out.prinf(),paraespecificarlacantidaddedecimalessolicitados.

2.5 Caracteres 27
Ejemplosdeentrada Ejemplosdesalida
2.72
2.718
2.71828
2.7182818
2.71828182846
2.7182818284590
3.14
3.141593
3.1415926536
3.14159265358979
1.618033988749895

3
Operadores aritm´eticos y lectura de
teclado
3.1.
Introduccio´n
En este cap´ıtulo se explica como trabajar con los valores enteros utilizando operaciones tanto en bits
individuales como en nu´meros. Como convertir de un tipo de datos a otro y finalmente como podemos
ingresarlosmismosporteclado.
3.2.
Trabajando en binario
Cuandoseaposibleespreferibletrabajarenbinario,dadoque,lascomputadorastrabajanennu´merosbinarios
y esto mejorara´ el tiempo de proceso. Los operadores disponibles para trabajar manejo de bits estan en la
tabla3.1.Analicemosunoaunoestooperadoresyveamoselusodecadaunodeellos.
3.2.1.
Eloperadordedesplazamiento
El operador de desplazamiento es el que permite recorrer bits a la izquierda o derecha. Si definimos un
nu´meroenterointi=10larepresentacio´nbinariadelcontenidodelavariableies1010.
Eloperadordedesplazamientoesunoperadorbinario.Estosignificaquetienedosoperadores,unnu´meroy
lacantidaddebitsadesplazar.Veamoselco´digosiguiente:
int i = 10;
i=i<<1;
Estosignificaquelosbitsdelavariableirecorrera´nalaizquierdaunlugar.Elresultadosera´ 20endecimal
o10100enbinario.
Si utilizamos el operador i >> 1 se desplazaran los bits a la derecha dando como resultado 101 cuyo
equivalentedecimales5.
Labasedelosnu´merosbinarioses2,porlotanto,agregarunceroaladerechaesequivalenteamultiplicarpor
dos.Eliminarunbitdeladerechaesequivalenteadividirpor2.Recorrer2bitsalaizquierdaesequivalente
amultiplicarpor2dosvecesoseamultiplicarpor22,recorrer3bits,multiplicarpor23,as´ısucesivamente.
Similarmenteocurrelomismoalrecorreraladerecha,perodividiendoenlugardemultiplicar.
Paraejemplificarmostramoslaspotenciasde2obtenidaspormediodedesplazamientos:
29

30 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
Cuadro 3.1 OperadoresBinarios
Operador Descripcio´n Ejemplo
<< Recorrer bits a la izquierda, insertando Sitenemos101yrecorremosunbitala
unbit0porladerecha.Losbitssobran- izquierdaelresultadoes1010
tesalaizquierdasepierden.
>> Recorrerbitsaladerecha,insertandoun Sitenemos101yrecorremosunbitala
bit0porlaizquierda.Losbitssobrantes derechaelresultadoes10
aladerechasepierden.
& Realiza una operacio´n lo´gica and bit a 101&110=100
bit
Realizaunaoperacio´nlo´gicaorbitabit 101110=111
| |
ˆ Realiza una operacio´n lo´gica xor bit a 101ˆ110=011
bit
Desplazamiento ResultadoBinario EquivalenteDecimal
1<<0 1 1
1<<1 10 2
1<<2 100 4
1<<3 1000 8
ydeformasimilarpodemosvereldesplazamientoaladerecha:
Nu´meroDecimal Desplazamiento Resultado
1 1<<1 1
2 1<<1 1
4 1<<1 2
8 1<<2 8
3.2.2. Eloperadorlo´gicoand
Eloperadorlo´gicoandserepresentaconels´ımbolo&ypermiterealizarestaoperacio´nlo´gicabitabit.La
tablasiguientemuestralosresultadosderealizarunaoperacio´nandentredosbits:
Operacio´n resultado
0&0 0
0&1 0
1&0 0
1&1 1
Sinosfijamoseneloperador&vemosquesolocuandoambosbitsson1elresultadoes1.Estoesequivalente
amultiplicarambosbits.¿Cua´leselusoparaesteoperador?Esteoperadorseutilizaparaaveriguarelvalor
deunooma´sbits.Porejemplositenemosunasecuenciadebitsyrealizamosunaoperacio´nand
xxxxyxyyxxyx
000011110000

3.2 Trabajandoenbinario 31
------------ and
0000yxyy0000
Noconocemosquesonlosbitsxyyperosisabemosqueelresultadosera´ elmismobitsihacemos&(and)
con1ydelatablapodemosverqueelresultadosera´ 0sihacemoslaoperacio´n&(and)con0.Lasecuencia
debits000011110000delejemplosedenominama´scara.
Siqueremosaveriguarsiunnu´meroespar,podemossimplementepreguntarsielu´ltimobitesceroyestose
puedehacerconunaoperacio´nanddondetodoslosbitssecolocanenceroyelbitdema´saladerechaen1.
Sielresultadoesceroelnu´merosera´ par,siesunoimpar.
3.2.3. Eloperadorlo´gicoor
Eloperadorlo´gicoorserepresentapor (barravertical)yrealizalaoperacio´nquesemuestraenlatablabit
|
abit:
Operacio´n resultado
00 0
|
01 1
|
10 1
|
11 1
|
Estaoperacio´npermitecolocarunbiten1veaquecadavezquesehace con1elresultadoessiempre1.
|
Cuandoqueremoscolocarbitsenunousamosestainstruccio´n.
Por ejemplo si tenemos 10100101 y deseamos cambiar los dos primeros bits de la derecha a 1, debemos
hacerorconlamascara11.
3.2.4. Eloperadorlo´gicoxor
Eloperadorlo´gicoxorserepresentaporˆ(acentocircunflejo)yrealizalaoperacio´nxorquesemuestraen
latablabitabit:
Operacio´n resultado
0ˆ0 0
0ˆ1 1
1ˆ0 1
1ˆ1 0
Estaoperacio´nesequivalenteasumarlosbits.Sirealizamosunaoperacio´nxorcondeunavariableconsigo
mismaesequivalenteaponerlavariableencero.Unadelasaplicacionesdelxoreselcambiartodoslosbits
deunavariable,lounosporcerosyloscerosporunos.Sirealizamosunaoperacio´nxor contodoslosbits
en1seobtendra´ esto.Porejemplo1010ˆ1111dara´ elresultado0101.
Otra caracter´ıstica es que si realizamos xor con un valor dos veces se obtiene otra vez el valor original.
Veamos,porejemplo,43=101011,57=111001sihacemos43ˆ57elresultadoes18=010010,ahorasi
hacemos43ˆ18obtenemosotravez57.Delmismomodo57ˆ18=43.

32 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
3.2.5.
Aplicacio´ndemanejodebits
Una de las aplicaciones del manejo de bits es el de mostrar un nu´mero entero por pantalla en binario.
Tomemosporejemploelnu´mero43=101011.Vemoselco´digo
int i = 43;
System.out.print(i);
Porpantallasevera´elnu´mero43.Ahorasiqueremosmostrarelequivalenteenbinario,tenemosquetrabajar
bitabit,yrealizamoslosiguiente:
1. Creamosunama´scaradetaman˜oigualaunentero,conun1enelprimerbitquedebemosmostrar
2. Realizamosunaoperacio´nand
3. Recorremosestebitalextremoderecho
4. Mostramoselbit
5. Recorremoslama´scaraunlugaraladerecha
6. Repetimoselprocesocontodoslosbits
Paraelejemploelco´digosera´:
int i = 43;
System.out.print(i +"=");
// mostramos el bit 5
int mascara = 32;
int bit = i & mascara;
bit = bit >> 5;
System.out.print(bit);
// mostramos el bit 4
mascara= mascara >>1;
bit = i & mascara;
bit = bit >> 4;
System.out.print(bit);
// mostramos el bit 3
mascara= mascara >>1;
bit = i & mascara;
bit = bit >> 3;
System.out.print(bit);
// mostramos el bit 2
mascara= mascara >>1;
bit = i & mascara;
bit = bit >> 2;
System.out.print(bit);
// mostramos el bit 1
mascara= mascara >>1;
bit = i & mascara;

3.3 Trabajandoconvariables 33
bit = bit >> 1;
System.out.print(bit);
// mostramos el bit 0
mascara= mascara >>1;
bit = i & mascara;
System.out.print(bit);
ParamostrarunavariableenteraenbinariopodemosusarlaclaseIntegeryelme´todotoBinaryStringconlo
cualInteger.toBinaryString(43) = 101011,perocomodijimos,muchasvecesesma´seficienteresolver
unproblemautilizandooperacionesenbinario.
Unsegundo ejemplo puede serempaquetar atributosen una solavariable. Suponga que tienetresatributos
un archivo: permiso para borrar, permiso para leer, permiso para escribir. Esto podemos almacenar de la
siguienteforma:
Nu´meroBinario EquivalenteDecimal Permisos
000 0 ninguno
001 1 lectura
011 3 lecturayescritura
111 7 lectura,escriturayborrar
Esto no solo reduce el almacenamiento, tambie´n simplifica la comparacio´n y bu´squeda. Si queremos
preguntarsitienelostresatributos:lectura,escriturayborraressuficientepreguntarsilavariableesiguala
7.
3.3.
Trabajando con variables
Para trabajar directamente en nu´meros sin preocuparnos de que internamente esta´n definidos en binario,
tenemoslassiguientesoperacionesbinarias:
Operacio´n Descripcio´n
+ Sumadedosvariable
- Restadedosvariables
* Multiplicacio´ndedosvariables
/ Divisio´ndedosvariables
% Hallardelrestodeunadivisio´n
ylassiguientesoperacionesincrementales
Operacio´n Descripcio´n
++ Incrementaenuno
-- Decrementaenuno
Sedenominanoperadoresbinarios,porque,tienedosoperadorescomoenlamultiplicacio´ndea b.Toman
∗
elnombredeunarioslosquetienenunsolooperador,comoen a.
−
Pararealizaroperacionesaritme´ticasentredosvariablesdelmismotiposimplementeutilizamoseloperador
deseadoyasignamoselresultadoaotravariable.PorejemploparasumasAconByguardarelresultadoen
C escribimosC =A+B.

34 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
La expresio´n 2+3 5 puede dar dos resultados de acuerdo al orden en que se realicen las operaciones.
∗
Si primero hacemos la suma 2+3 = 5 y multiplicamos por 5 el resultado es 25 si primero hacemos la
multiplicacio´n3 5=15yluegolasumamos2elresultadoes17.Elresultadodebeevaluarseenfuncio´nde
∗
laprioridaddelosoperadores.Primeroseevalu´alamultiplicacio´nydespue´slasuma.
Losoperadoresquerealizanoperacionesincrementales,solotrabajansobreunavariable.PorejemploA++
incrementalavariableAenuno.
Losoperadoresseevalu´andeacuerdoalordendeprecedenciaquesemuestraenlasiguientetabla.Sitienen
elmismoordendeprecedenciaseevalu´andeizquierdaaderecha.
Prioridad Operador
1 ()
2 ++
−−
3 */%
4 +-
5 >>,<<
8 &
6 ˆ
7
|
3.3.1.
Ejemplosdeexpresiones
Las siguientes expresiones se evalu´an de acuerdo a la prioridad de los operadores y dan los resultados
mostrados:
Expresio´n Resultado
3+2 3 Primeroserealizalamultiplicacio´nluegolasumaelresultadoes9
∗
(3+2) 3 Primero se realizan las operaciones entre pare´ntesis luego la multiplicacio´n el
∗
resultadoes15
(3+2 3) 2 Primero se realiza lo que esta entre pare´ntesis de acuerdo a la prioridad de
∗ ∗
operaciones,dando9luegosemultiplicapor2elresultadoes18
3/2 3 Comolasoperacionessondelamismaprioridadprimerosehace3/2comoson
∗
nu´merosenteroselresultadoes1luegosemultiplicapor3dando3
3 3/2 Primerosehace3 3=9divididopor2da4
∗ ∗
3,0/2,0 3,0 Comolosnu´merossondepuntoflotante3,0/2,0elresultadoes1,5por3da4.5
∗
++a+b Primeroseincrementaelvalordeayluegosesumab
a+b++ Primerosesumaa+bluegoseincrementaelvalordeb
3.3.2.
LaclaseMath
Como se ve no hay operadores para hacer ra´ız cuadrada, exponencial, funciones trigonome´tricas, etc. Para
estasfuncionesdisponemosdelaclaseMath.Latablamuestraalgunosme´todosdelaclaseMath.

3.4 Operadoresdeasignacio´n 35
Me´todo Descripcio´n
Math.abs(a) Devuelveelvalorabsolutodea
Math.sqrt(a) Devuelvelara´ızcuadradadea
Math.pow(a,b) Devuelveelvalordeab
Math.PI DevuelvelaconstantePI
Math.hypot(a,b) Devuelve√a2+b2
Math.max(a,b) Devuelveelma´ximoentreayb
Math.min(a,b) Devuelveelm´ınimoentreayb
Porejemplo,dadosdospuntosA,B dadosporsuscoordenadasa ,a yb ,b ,parahallarladistanciaentre
1 2 1 2
dospuntosestospuntosescribimoslaexpresio´n:Math.sqrt((a b ) (a b )+(a b ) (a b )).
1 1 1 1 2 2 2 2
− ∗ − − ∗ −
3.4.
Operadores de asignacio´n
Para facilitar la escritura de expresiones se han creado los operadores de asignacio´n. Por ejemplo si
necesitamos realizar una operacio´n con una variable ydeseamos guardar elresultado enlamismavariable
utilizamoslosoperadoresdeasignacio´n.Porejemploa+=besequivalenteaa=a+b.
Ejemplo Equivalencia
a+=expresion a=a+expresion
a =expresion a=a expresion
− −
a =expresion a=a expresion
∗ ∗
a/=expresion a=a/expresion
a%=expresion a=a%expresion
3.5.
Convertir el tipo de datos
Pararealizarconversionesdedatosesnecesariohacerunacast.Estoselogracolocandoeltipodedatoalque
queremosconvertirentrepare´ntesisdelantedelavariable.Veamosalgunosejemplos.
Para eliminar los decimales de una variable de punto flotante la llevamos a una de tipo entero como
sigue
float f = 34.56;
int i = (int)f;
Sideseamosqueunavariableintseconviertaenlong
int i = 34;
long l = (long)i;
Sihacemoselprocesoinversovaledecirconvertirdelongaint,soloseobtieneelresultadocorrectosi
el valor puede ser almacenado en una variable entera. El co´digo siguiente claramente da un resultado
equivocado.
long l = Long.MAX_VALUE/100;
int i = (int)l;
System.out.println(l);

36 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
System.out.println(i);
El valor de l es 92233720368547758 y el resultado en la variable i es 2061584302. Claramente
incorrecto.
Enlosnu´merosdepuntoflotantesetrabajadelamismaforma
double d = 55.34;
float f = (float)d;
Sielvalornopuedealmacenarseenlavariablef elresultadoesInfinity-
Loscaracteresesta´nrepresentadosporsuequivalenteascii,queesunnu´meroentero.sitenemosunavariable
enterade8bitspodemosescribirelcaracterequivalentepormediodecast.Elejemplosiguientemuestrapor
pantallalaletraA.
int i=65;
System.out.println((char)i);
3.6.
Lectura del teclado
ParaleerdatosdeltecladoutilizamoslaclaseScanner.Parapoderutilizarestaclaseesnecesarioindicaral
compilador donde se encuentra. Esto se realiza con la instruccio´n import java.util.Scanner que se incluye
al principio del programa. Tambie´n se puede colocar import java.util.* Esto u´ltimo indica que queremos
importartodaslasclasesdeimportjava.util.Laconvenienciadeespecificarunaporunalasclasesesmejorar
eltiempodecompilacio´nenprogramasgrandes.
Seguidamente es necesario crear una instancia de la clase Scanner para poder utilizar los me´todos de la
claseyleerdelteclado.EstopodemoshacerconScannerlee=newScanner(System.in).ElnombreSystem.in
indicaquelosdatosseingresarandelteclado.
Paraleerunavariableenteraelco´digoquedacomosigue:
import java . util .Scanner;
public class programa2
{
public static void main(String [] args)
{
Scanner lee =new Scanner(System. in );
int i = lee . nextInt ();
}
}
CuandocreamosunainstanciadelaclaseScanner loquehacemosesiniciarunflujodedatosnuevodesde
elteclado.Cadalecturadeunavariableenterainiciadespue´sdelosespaciosyterminacuandoseencuentra
elprimerespacio,queseutilizacomodelimitadorentrenu´mero.Porejemploparaleerdosnu´merosi,j que
esta´nenunal´ınea
123 987
Codificamos:

3.6 Lecturadelteclado 37
import java . util .Scanner;
public class programa2
{
public static void main(String [] args)
{
Scanner lee =new Scanner(System. in );
int i = lee . nextInt ();
int j = lee . nextInt ();
}
}
Silosdatosdelaentradaesta´ndefinidosenmu´ltiplesl´ıneaselresultadoeselmismo.
En caso de que la entrada no iguale con la del tipo de datos que queremos leer el Java dara´ el error
java.util.InputMismatchException.
Paraleerdatosdeltecladoexistenlossiguientesme´todos:
Me´todo Descripcio´n
next() Leerunacadenadecaractereshastaencontrarunespacio
nextInt() Leerunnu´meroentero
nextFloat() Leerunnu´merodepuntoflotante
nextDouble() Leerunnu´merodetipoDouble.
nextLong() Leerunnu´merodetipoLong
nextLong(base) Leerunnu´merodetipoLongescritoenlabaseespecificado.
nextShort() Leerunnu´merodetipoShort
nextLine() Leertodaunal´ıneayalmacenarenunacadena.
Porejemplosiqueremosconvertirunnu´merodeescritoenbaseoctal,adecimal,podemosutilizarelme´todo
nextLong(8)luegoalimprimirobtendremoselequivalenteendecimal.Siingresamos120120alejecutarel
siguienteprogramnaobtendremos420queessuequivalenteendecimal.
import java . util .Scanner;
public class programa2
{
public static void main(String [] args)
{
Scanner lee =new Scanner(System. in );
Long i = lee .nextLong(8);
System. out . println (i );
}
}
Comoveconoceryutilizarlosdiferentesme´todosdisponiblessimplificaeldesarrollodeprogramas.

38 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
3.7.
Errores de redondeo
Tipo Descripcio´n Taman˜o
int Tipo entero con un rango desde 2,147,483,648 hasta 4bytes
−
2,147,483,647
byte Describeunsolobyteconunrangodesde 128hasta127 1byte
−
short Enteropequen˜oconunrangodesde?32768hasta32767 2bytes
long Entero grande con un rango des- 8bytes
de 9,223,372,036,854,775,808 hasta
−
9,223,372,036,854,775,807
double Dobleprecisio´ndepuntoflotanteconunrangode 10308 pre- 8bytes
±
cisio´nde15d´ıgitosdecimales
float Simpleprecisio´ndepuntoflotanteconunrangode 1038
±
char Tipocara´cterrepresentandolacodificacio´nascii:definidaenel 2bytes
equipo
boolean Valorqueadmitesoloverdaderoofalso 1bit
Enmuchoscasosseproducenerroresderedondeocuandonosepuedenconvertirexactamentelosdatos.
double f = 4.35;
System.out.println(100 * f);
// Imprime 434.99999999999994
Utiliceelme´todoroundpararedondearnu´merosdepuntoflotante.
long redondeado = Math.round(balance);
Paraconvertirdetipoutilicecastcolocandoeltipoentrepare´ntesis.
(int) (balance * 100)
Enlasvariablesdepuntoflotantehayquetomarunaatencio´nespecialalaprecisio´n.Comolasvariablesde
puntoflotantenoseconviertenabinarioenformaexactaelsiguienteprogramadara´ comorespuestafalso.
double x = 1.0 - 0.1 - 0.1 - 0.1 - 0.1 - 0.1;
System.out.println(x == 0.5);
3.8.
Ejercicios

3.8 Ejercicios 39
3.8.1.
JV-1222:Sumade2nu´meros
Escribaunprogramaqueleadosnu´merosenterosseparadosporunespacioeimprimalasuma.
Entrada
Laentradaconsistededosnu´merosseparadosporunespacio.
Salida
Lasalidaconsistedeunal´ıneaconlasumadelosnu´meros.
Ejemplosdeentrada Ejemplosdesalida
22 44 66

40 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
3.8.2.
JV-1223:Sumade3nu´meros
Escribaunprogramaqueleatresnu´merosenterosseparadosporunespacioeimprimalasuma.
Entrada
Laentradaconsistedeunalineacontresnu´merosenterosseparadosporunespacio.
Salida
Lasalidaconsistedeunal´ıneaconlasumadelostresnu´meros.
Ejemplosdeentrada Ejemplosdesalida
22 44 -10 56

3.8 Ejercicios 41
3.8.3.
JV-1227:Divisio´nentera
Escribirunprogramaqueleadosnu´merosnaturalesayb,conb > 0,eimprimirelcocientedyelrestor,
de dividir a entre b. Recuerde que, por definicio´n, d y r deben ser nu´meros enteros, tal que 0 r < b y
≤
d b+r =a.
∗
Entrada
Laentradaconsistededosnu´merosenterosa,b>0.
Salida
Imprimirunal´ıneaconladivisio´nenterayelrestodeadivididoporb,separadosporunaespacio.
Ejemplosdeentrada Ejemplosdesalida
32 6 5 2

42 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
3.8.4.
JV-1230:Descomponereltiempo
Tenemosunama´quinaquetieneunapequen˜apantallaenelqueindicacuantossegundosllevafuncionando.
Elproblemaradicaenqueparaloshumanosesmuydif´ıcilleereltiemposolamenteensegundos,esporeso
quedebeshacerunprogramaquedescompongaestenu´merodesegundosaunformatoqueseamasfa´cilde
leer.
Este formato consiste en descomponer ese nu´mero de segundos en horas, minutos y segundos. Ademas no
puedesercualquierdescomposicio´n,debeserunadescomposicio´nva´lida,unadescomposicio´nesva´lidasi
no podemos tomar alguna cantidad de segundos de la descomposicio´n y convertirla en un minutos, y no
podemostomaralgunacantidaddeminutosdeladescomposicio´nyconvertirlaenhoras.
Entrada
Laentradaconsisteenunnu´meroenteroquerepresentalacantidaddesegundosqueindicalama´quina.
Salida
Escribaenlasalidalacantidaddehoras,minutosysegundosseparadosporunespacio.
Ayuda
5594 Formatova´lido
⇒
5614 Formatoinva´lido,sepuedentomar60min.yconvertirloen1hora
⇒
271540 Formatova´lido
⇒
35123 Formatoinva´lido,sepuedentomar2minutos(120seg.)delcontadordesegundos.
⇒
Ejemplosdeentrada Ejemplosdesalida
3661 1 1 1

3.8 Ejercicios 43
3.8.5.
JV-1231:Sumeunsegundo
Dadaslashoras,minutosysegundosselepidesumarunsegundo.
Entrada
La entrada consiste de 3 nu´meros enteros separados por un espacio que representan las horas minutos y
segundos.Dondehoras<24,minutos<60,segundos<60.
Salida
Imprimaenlasalidalanuevahoradelrelojenformatomostradoenelejemplo.Lashoras,minutosysegundos
debenestarenelsiguienteformato:XX:YY:ZZ
Sedebeponercerosalaizquierdadelosnu´merossiesnecesario.
Ejemplosdeentrada Ejemplosdesalida
11 33 15 11:33:16

44 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
3.8.6.
JV-1265:MonedasBrita´nicas
Antesdelan˜o1971,GranBretan˜autilizo´ unsistemademonedasqueseremontaalae´pocadeCarlomagno.
Las tres principales unidades de la moneda brita´nica fueron el penique, el chel´ın, y la libra. Se ten´ıan las
siguientesequivalencias,existen12peniquesenunchel´ıny20chelinesenunalibra.Dadounacantidadde
monedaspeniquessequiereconvertirestacantidadenlibras,chelinesypeniquesparaestoseprocededela
siguientemanera,laprimeraconversio´nsera´ demonedasdepeniquesasuequivalenciama´ximaenlibras,y
luego convertir la mayor cantidad de peniques restantes como sea posible hacia su equivalente en chelines
yelrestantesemantieneenpeniques.Devuelveestosdatosenunvectordeenteroscontreselementosque
contienelaequivalenciaenmonedasdelibras,monedasdechelines,yelnu´merodemonedasdeunpenique,
eneseorden.
Entrada
LaentradadedatosconsisteenunenteroAquerepresentalacantidaddemonedasdisponibleenpeniques,
elnu´meroesta´ definidocomoseindica0 A 10000
≤ ≤
Enlaentradahayunsolodato.Semuestranmu´ltiplesdatoscomoejemplo.
Salida
Escribaparacadacasodepruebatresnu´meros,loscualessonelequivalenteenlibras,chel´ınypeniques.
Ejemplosdeentrada Ejemplosdesalida
533 (2, 4, 5)
0 (0, 0, 0)
6 (0, 0, 6)
4091 (17, 0, 11)
10000 (41, 13, 4)

3.8 Ejercicios 45
3.8.7.
JV-1370:Bits
Las computadoras operan en nu´meros binarios. Casi todos los ca´lculos se realizan manipulando 0’s y 1’s.
Paraquelascomputadoraspuedanutilizarlosnu´merosqueledamoshayqueconvertirlosdelabase10que
normalmenteusamos,alabasebinaria(2).Enmuchasocasionesesu´tildeterminarcuantosbitsserequieren
pararepresentarunnu´mero,conlafinalidaddeahorrarespacio.Porejemplocualquiernu´meromenora256
sepuederepresentarcon8bits.
Para hallar el equivalente decimal de un nu´mero binario procedemos como sigue: Para cada nu´mero 1
sumamoslaspotencias 2i donde ielelnu´meroded´ıgitosaladerecha deluno.Porejemplo elequivalente
decimaldelnu´merobinario10100sehallacomosigue:aladerechadelprimer1hay4d´ıgitosdando24 =16,
aladerechadelsegundo1haydosd´ıgitosquerepresenta22 = 4.Sumandoambostenemossuequivalente
decimalquees20
.
Entrada
Losdatosdeentradaconsistendevarioscasosdeprueba.Cadacasodepruebavieneenunal´ıneaquecontiene
elnu´meroquequeremosrepresentarenbinario.
Enelejemplosemuestranvarioscasosdeprueba.Laentradaconsistedeunosolo.
Salida
Porcadacasodepruebaescribaenunal´ıneaelnu´merom´ınimodebitsqueserequierepararepresentareste
nu´mero.
Ejemplosdeentrada Ejemplosdesalida
32 6
12 4
1 1
1500 11

46 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
3.8.8.
JV-1247:Nu´merobinarioreverso
Escribaunprogramaqueleeunenteroeimprimesurepresentacio´nbinariaenformareversa.
Entrada
Laentradaconsistedeunnu´meroenteronatural
Salida
Imprimalarepresentacio´nbinariaenformareversaconelnu´merodecerosalasizquierdacomoserequiera
Ejemplosdeentrada Ejemplosdesalida
16 00001

3.8 Ejercicios 47
3.8.9.
JV-1429:Cambiarunbit
Elproblemapidecambiarundeterminadobitaunnumeroentero.Recordamosquelosnu´merosenterosson
de32bits.
Supongamos que tenemos el nu´mero 10 cuya representacio´n binaria es 1010. Ahora nos piden cambiar el
tercerbita1,elresultadosera´ 1110cuyarepresentacio´ndecimalesel14.
Entrada
La entrada consiste de un nu´mero entero y el bit que queremos cambiar. En el ejemplo de entrada hay
mu´ltiplesejemplos,sinembargocadacasodepruebasolotraeuncaso.
Salida
Enlasalidaescribaenunal´ıneadosnu´merosseparadosporunespacio.Elprimeroelresultadodecolocar
elbitsolicitadoaunoyelsegundoelresultadodecambiarelbitsolicitado,siesunocambiea0ysiescero
cambiea1.
Ejemplosdeentrada Ejemplosdesalida
1234 7 1234 1106
10 3 10 2
10 2 14 14

48 Cap´ıtulo3 Operadoresaritme´ticosylecturadeteclado
3.8.10.
JV-1228:Mayu´sculasyminu´sculas
Sepidequeleaunaletraysiesminu´sculalaconviertaenmayu´sculayviceversa.
Paraleeruncaracterdeltecladoseutilizalasiguientesecuenciadeinstrucciones:
Scannerlee=newScanner(System.in);
charc=lee.nextLine().charAt(0);
Entrada
Laentradaconsistedeunaletraenunal´ınea.
Salida
Lasalidaconsistedeunaletradeacuerdoalenunciado.
Ejemplosdeentrada Ejemplosdesalida
a A

3.8 Ejercicios 49
3.8.11.
JV-1428:Distanciaentredospuntos
DadaslascoordenadosdedospuntosP1=(x1,y1)yP2=(x2,y2)hallarladistanciaentredospuntos.
Lafo´rmulaparaladistanciadedospuntoses
distancia= ((x1 x2)2+(y1 y2)32)
− −
p
Entrada
La entrada consiste de cuatro nu´meros con decimales, que representan las coordenadas de los dos puntos
x1,y1,x2,y2respectivamente.
Salida
Escribaunal´ıneaconladistanciadelosdospuntoscondosdecimales.
Ejemplosdeentrada Ejemplosdesalida
1,1 2,3 -2,2 3,33 3.46

4
Estructuras de control
4.1.
Introduccio´n
Loslenguajesdeprogramacio´nimplementantrestiposdeinstrucciones
Instruccionesdeasignacio´n
Instruccionesdeiteracio´n
Instruccionesdecomparacio´n
Losoperadoresdeasignacio´nyafueronexplicados,permitenasignarunvaloraunavariable.Losoperadores
de iteracio´n permiten repetir bloques de instrucciones. Y los operadores de condicio´n se utilizan para
compararvalores.Enelcap´ıtuloexplicaremose´stasinstruccionesyelusoenlaresolucio´ndeproblemas.
4.2.
Agrupamiento de instrucciones
Lasinstruccionessepuedenagruparenbloquesconelusodecorchetes .Estopermitequelasdefiniciones
{}
devariablestenganuna´mbitodevigencia.Vemoselco´digosiguiente:
{
int i=1;
System.out.println(i);
}
System.out.println(i);
La variable i esta´ definida dentro de un bloque y por esto solo es accesible en su interior. Esto se puede
apreciar en las instrucciones System.out.println(i). La primera instruccio´n permite mostrar el valor de i en
pantalla. La segunda que esta fuera del bloque muestra el error cannot be revolved que indica que es una
variablenoaccesibleenestelugar.
Siqueremoshacerestavariabledisponibledentroyfueradelbloquehayquedefinirlafueradelbloque.
int i=1;
{
System.out.println(i);
}
System.out.println(i);
Lasvariablesquesedefinendentrodelbloquesedenominanvariableslocales.Enotroscasossedenominan
variablesglobales.
51

52 Cap´ıtulo4 Estructurasdecontrol
4.3.
Estructuras de control condicionales
Lasestructurasdecontrolcondicionalessonlasquenospermitencompararvariablesparacontrolarelorden
deejecucio´ndeunprograma.Estasestructurasdecontrolimplementanconlainstruccio´nif,ifelse,ifelseif,y
?.Estasinstruccionesnospermitendecidirqueciertasinstruccionesquecumplanunadeterminadacondicio´n
seejecutenono.
4.3.1.
Estructuradecontrolif
Eldiagrama4.1muestraelflujodeejecucio´ndeunainstruccio´nif.
falso
if(condición)
Verdadero
Bloque de instrucciones
Figura 4.1 Flujodeejecucio´ndeunif
LasintaxisdeJavaes:
if (condici´on) {
bloque de instrucciones
}
o
if (condici´on)
instruccio´n;
Notequedespue´sdelospare´ntesisdelif nosecolocaunpuntoycoma.
4.3.2.
Operadorescondicionales
Losoperadorescondicionalesparacompararvariablessemuestranenlatablasiguiente:

4.3 Estructurasdecontrolcondicionales 53
Operador Descripcio´n
== igual
< menorque
<= menoroigual
> mayorque
>= mayoroigual
!= noigual
! negar
Los operadores condicionales trabajan con dos variables y el resultado puede ser verdadero (true) o falso
(false).Porejemploa > b,a == b,etc.Hayquetomarencuentaquelosoperadores==,<=,> 0,! =se
escribensinespacios.
4.3.2.1. Ejemplo.
Supongamosquequeremosresolverlaecuacio´nax+b = 0.Seingresanlosvaloresdea,bporteclado,y
seimprimeelvalorcalculadodex.Lasolucio´ndeestaecuacio´nesx = b/a.Comosabemossoloexiste
−
solucio´nsiaesmayorquecero.Pararesolverestorealizamoselsiguienteprograma:
import java . util .Scanner;
public class Ecua
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int a= lee . nextInt ();
int b= lee . nextInt ();
if (a !=0)
System. out . println (( float) b/a);
−
}
}
Lainstruccio´nif(a!=0)verificaqueserealizara´unadivisio´nporcero.Cuandoaesdiferenteacerosecalcula
elresultadodex.Cuandoa=0noobtieneningu´nresultado.
4.3.3.
Estructuradecontrolifelse
Eldiagrama4.2muestraelflujodeejecucio´ndeunainstruccio´nifelse.
LasintaxisdeJavaes:
if (condici´on) {
bloque de instrucciones 1
}
else {
bloque de instrucciones 2
}
o

54 Cap´ıtulo4 Estructurasdecontrol
Verdadero
falso (else)
if(condición)
Bloque de instrucciones 1 Bloque de instrucciones 2
Figura 4.2 Flujodeejecucio´ndeunifelse
if (condici´on)
instruccio´n1;
else
instruccio´n2;
Estainstruccio´nnosdicequesicumplelacondicio´nseejecutaelbloquedeinstrucciones1ysinosecumple
seejecutalasecuenciadeinstrucciones2.
Consideremos el ejemplo anterior para hallar la solucio´n de ax + b = 0. Utilizando la estructura if else
podemosmostrarunmensajeindicandoquenoexistesolucio´n.Elco´digoes:
import java . util .Scanner;
public class Ecua
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int a= lee . nextInt ();
int b= lee . nextInt ();
if (a !=0)
System. out . println (( float) b/a);
−
else
System. out . println (”No existe una solucio´n ”);
}
}
.
4.3.4.
Estructuradecontrolifelseif
Muchasvecesdebemosanidarlasinstruccionesif.Estosepuedehacercomosigue:
if (condicion1)
{
instrucciones1
if (condicio´n2)
{

4.3 Estructurasdecontrolcondicionales 55
instrucciones2
}
else
{
instrucciones2
}
else
{
instrucciones3
}
Esteformadeanidarsepuederepetirlasvecesqueseanecesariosinunl´ımite.Ahorapodemosmejorarel
programapararesolverax+b=0considerandoelcasoenquea=b=0enelcualpondremosunmensaje
apropiado.Elprogramaquedacomosigue:
import java . util .Scanner;
public class Ecua
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int a= lee . nextInt ();
int b= lee . nextInt ();
if (a !=0)
System. out . println (( float) b/a);
−
else
{
if (b==0)
System. out . println (”No puede ingresar a y b en 0”);
else
System. out . println (”No existe una solucio´n ”);
}
}
}
.
4.3.5.
Conectoreslo´gicosand,or
Lasexpresioneslo´gicaspuedenasociarseatrave´sdeconectoreslo´gicosand yor.Enjavae´stosconectores
representan por && y respectivamente. Vea que son diferentes a las operaciones con bits que tienen un
||
solos´ımbolo.
Conestasinstruccionespodemosrealizarcomparacionesma´scomplejas.Porejemplo(a > b)&&(c > d).
Quesignificaquedebecumplirselaprimeracondicio´nylasegundacondicio´nsimulta´neamente.
Latablasiguientemuestracomotrabajaeloperadorand.
Expre.A Operador Expre.B Resultado
true && true true
true && false false
false && true false
false && false false

56 Cap´ıtulo4 Estructurasdecontrol
Latablasiguientemuestracomotrabajaeloperadoror.
Expre.A Operador Expre.B Resultado
true true true
||
true false true
||
false true true
||
false false false
||
Latablasiguientemuestracomotrabajaeloperadornot.
Operador Expre. Resultado
! true false
! false true
4.3.6.
Prioridaddelosoperadores
Losconectoreslo´gicosseprocesandeacuerdoalsiguienteordendeprioridades:Primerolospare´ntesislas
instrucciones and y despue´s las or. Veamos un ejemplo: Sea a = 1,b = 2,c = 1 y deseamos evaluar la
expresio´n(a>b)&&(b<c) (a==c)
||
a>b Oper. b<c Oper. a==c
false && false true
||
Primero realizamos las operaciones and y tenemos false&&false cuyo resultado es false. Continuamos
con la operacio´n or y tenemos que false true que da true. Para los valores dados esta expresio´n dara´
||
comoresultadoverdadero.
Siqueremoscambiarelordendeevaluacio´ndebemosusarlospare´ntesisquedando(a > b)&&((b < c)
||
(a==c)).Enestecasooperacio´nordafalse trueestrueyluegohaciendoandconfalseelresultado
||
esfalse,quecomove,esdiferentealanterior.
4.3.7.
Propiedadesyequivalencias
Enlautilizacio´ndelosoperadoreslo´gicosesnecesarioconocerlassiguientesequivalencias.
Expresio´n Equivalencia Descripcio´n
!(!a) a Doblenegacio´n
!(a&&b) !a !b negacio´ndeunand
||
!(a b) !a&&!b) negacio´ndeunor
||
Lasequivalenciasdosytres,sedenominanleyesdeDeMorgan.Cuandotenemosunaseriedecondiciones
podemosaplicarestasequivalenciasparasimplificarlasexpresioneslo´gicas.
4.3.8.
Estructuradecontrol?
Laestructuradecontrol?esequivalenteaunaestructuraifelse.Lasintaxises:
varibale=condicion?expresio´nporverdad:expresio´nporfalso;
Porejemplosideseamoshallarelma´ximoentreaybyguardarelresultadoenlavariablem,utilizandoif
elselacodificacio´nescomosigue:

4.3 Estructurasdecontrolcondicionales 57
if (a>b)
m=a;
else
m=b;
Utilizandolaestructura?lasintaxisparahallarelma´ximoes:
m=a>b?a:b;
Loqueexpresaestainstruccio´nesquesia > bentoncesmtomaelvalordeaenotroscasostomaelvalor
deb.
4.3.9.
Estructuradecontrolswitch
Para introducir la instruccio´n switch supongamos que tenemos las notas de 0 5, y queremos imprimir
−
el texto reprobado para las notas 1,2,3, el texto raspando cuando la nota es 4, y aprobado cuando es 5.
Utilizandounasecuenciadeinstruccionesifelsesecodificacomosigue:
import java . util .Scanner;
public class EjeSwitch
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int nota=lee . nextInt ();
if (nota==1)
System. out . println (”Reprobado”);
else
if (nota==2)
System. out . println (”Reprobado”);
else
if (nota==3)
System. out . println (”Reprobado”);
else
if (nota==4)
System. out . println (”Raspando”);
else
if (nota==5)
System. out . println (”Aprobado”);
}
}
Esteco´digocomoveesmuypocoentendible,pocomodificable,ypropensoaerror.
Lainstruccio´nswitchpermiteresolverestosproblemas.Lasintaxises
switch (variable) {
case valor entero : instrucciones; break;
case valor entero : instrucciones; break;
case valor entero : instrucciones; break;

58 Cap´ıtulo4 Estructurasdecontrol
}
Estainstruccio´ntrabajaexclusivamentesobreunvalorentero.Encadainstruccio´ncasesecomparaelvalor
indicadoconelvalordelavariable.Siesmenoroigualseingresaalasinstruccionesqueesta´ndespue´sde
losdospuntos.Lainstruccio´nbreakhacequelasecuenciacontinu´ealfinaldelbloque.Elejemploanterior
utilizandolainstruccio´nswitchsecodificacomosigue:
import java . util .Scanner;
public class EjeSwitch
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int nota=lee . nextInt ();
switch (nota)
{
case 1:
case 2:
case 3: System. out . println (”Reprobado”); break;
case 4: System. out . println (”Raspando”); break;
case 5: System. out . println (”Aprobado”); break;
}
}
}
Como se ve es una codificacio´n ma´s simple de entender. ¿Que significan las instruciones case dejadas en
blanco? Estas lineas no haran ningu´n proceso. Cuando nota sea 1 o 2 pasara directamente al caso 3, y
mostrarareprobado.Tambie´npodemoseliminarestainstruccionesyobtenerelmismoresultado.
4.4.
Estructuras de control iterativas
Lasinstruccionesdeiteracio´n,soninstruccionesquepermitenrepetirvariasvecesunbloquedeinstrucciones.
Se conocen como estructuras de control repetitivas o iterativos. Tambie´n se conocen como bucles o ciclos.
Nospermitenresolverdiversostiposdeproblemasdeformasimple.
Supongamos que deseamos sumar una cantidad de nu´meros le´ıdos del teclado. Es posible escribir un
programaqueleaunnu´meroysume,luegoleaotronu´merosume,etc.Estaestrategiageneralossiguientes
problemas:
Elco´digoser´ıamuylargo
Siaumentamosma´sdatosasumardebemosaumentarlasinstrucciones
Espropensoatenererrores
Sihayquehacercambiospuedesermuymoroso
Muchaspartesdelprogramavanaestarduplicadas.
4.4.1.
Ciclofor
Elciclofortienelasiguientesintaxis:

4.4 Estructurasdecontroliterativas 59
for (expresi´on 1; expresi´on 2; expresi´on 3) {
bloque de instrucciones
}
Elprocesodeestainstruccio´nescomosigue:
1. Seejecutanlasinstruccionesdefinidasenexpresio´n1
2. Seevalu´alaexpresio´n2.Siesverdaderaseejecutaelbloquedeinstrucciones
3. Seejecutanlasinstruccionesdeexpresio´n3ysevuelvea2
Eldiagrama4.3muestraundiagramadecomoseejecutaelciclofor.Veamosalgunosejemplosdeutilizacio´n.
Expresión 1
falso
Expresión 2
Verdadero
Bloque de instrucciones
Expresión 3
Figura 4.3 Diagramadelainstruccio´nfor
Queremoscalcularelfactorialdeunnu´meron,quesedefinecomon!=(n)(n 1)(n 2)...,1.Paraestohay
− −
queconstruirunbucleconunvalorquevar´ıadesde1hastan.Dentrodelcicloserealizalamultiplicacio´n.
Enlaexpresio´n1crearemosunavariablequenosservira´ paracontarelnu´merodeiteraciones,queeneste
casoesn.Estohacemosconlainstruccio´ninti=1.Alponerintcomotipoparalavariableihacemosque
iseaunavariablelocaldentrodelbloquedeinstrucciones.

60 Cap´ıtulo4 Estructurasdecontrol
Luego definimos la expresio´n 2 que regula la finalizacio´n del ciclo. En este caso debemos hacer variar el
valordeihastaquetomeelvalorden.Lacondicio´nparacontrolarlafinalizacio´nesi<=n.Mientrasque
secumplaestacondicio´nseejecutaelbloquedeinstrucciones.
Finalmentevienelaexpresio´n3.Aqu´ıincrementamoselvalordeienunoconlainstruccio´ni++.
Ahoraelco´digo que resuelve elproblema. Iniciamos una variable queutilizaremos parahallar elfactorial.
Estavariableladenominaremosf ylainicializamosen1.Luegopodemosmultiplicarporiyas´ıalfinalizar
elcicloforf tendra´ elfactorialden.Elco´digoparacalcularelfactorialde5es:
public class fact
{
public static void main(String [] args)
{
int n=5,f=1;
for ( int i=1;i<=n; i++)
{
f=f i ;
∗
}
System. out . println (f );
}
}
Hay que ver que la variable f y la variable n fueron definidas fuera del ciclo. Si nos fijamos luego de la
instruccio´nfornosecolocaunpuntoycomaparaevitarquelamismatermineantesdeiniciadoelbloquede
instruccionesaejecutar.
Unaformaabreviadadeescribirpuedeser:
public class fact
{
public static void main(String [] args)
{
int f=1;
for ( int i=1,n=5;i<=n;f=f i , i++);
∗
System. out . println (f );
}
}
En este co´digo en el primer bloque de instrucciones hemos agregado la definicio´n de la variable n con su
valor inicial 5. En el tercer bloque hemos agregado la instruccio´n que calcula el factorial. Con esto no se
requieredefinirunbloque,todoquedacontenidoenlainstruccio´nfor.Estaeslarazo´nporlaquecolocamos
unpuntoycomaalfinallainstruccio´n.
Veamosotroejemplo.Sequierehallarelresultadodelaexpresio´n:
i=10
s= i2
i=0
X
Paraesteproblemainicializamosunavariablesen0.Luegoconunforpodemosvariarientodoelrangode
lasuma.Elco´digoresultantees:
public class suma
{
public static void main(String [] args)
{
int s=0;

4.4 Estructurasdecontroliterativas 61
for( int i = 0;i<=10;i++)
{
s+=(i i );
∗
}
System. out . println (s );
}
}
Ahora si conocemos una expresio´n que nos de directamente el resultado de la suma, el programa es ma´s
eficiente. Dado que demora mucho menos tiempo de proceso. En muchas expresiones esto es cierto, en
cambioparaotrasnoesposible.Enelejemploquemostramosesposible:
i=n
s= i2 =n(n+1)(2n+1)/6
i=0
X
4.4.2.
Ciclowhile
El ciclo while permite ejecutar las instrucciones de un bloque hasta que se cumpla cierta condicio´n. la
codificacio´ndeestainstruccio´nescomosigue:
while (expresi´on) {
bloque de instrucciones
}
El diagrama 4.4 muestra como se ejecuta el ciclo while. Para asegurar que se llegue a la condicio´n de
falso
Expresión
Verdadero
Bloque de instrucciones
Figura 4.4 Diagramadelainstruccio´nwhile
finalizacio´ndebeexistiralgoquehagavariarlacondicio´ndentrodelciclo.Elejemploquerealizamospara
hallarelfactorialtambie´npuederealizarseutilizandounainstruccio´nwhile.elprogramasiguientemuestra
estaimplementacio´n.

62 Cap´ıtulo4 Estructurasdecontrol
public class fact
{
public static void main(String [] args)
{
int n=5,f=1, i=1;
while (i<=n)
{
f=f i ;
∗
i++;
}
System. out . println (f );
}
}
Larelacio´nqueexisteentreuncicloforywhileescomosigue:
for (expresi´on 1; expresi´on 2; expresi´on 3) {
bloque de instrucciones;
}
Equivalea
expresi´on 1;
while(expresio´n 2) {
bloque de instrucciones;
expresi´on 3;
}
4.4.3.
Ciclodowhile
El ciclo do while se utiliza para garantizar que el flujo del programa pase una vez por el bloque de
instrucciones.Lasintaxisescomosigue:
do {
bloque de instrucciones
} while (expresi´on);
Eldiagrama4.5muestracomoseejecutaelciclodowhile.Elprogramadefactorialmostradopuedetambie´n
resolverseutilizandounciclodowhile.Elprogramasiguientemuestralaformaderesolverelmismo.
public class fact
{
public static void main(String [] args)
{
int n=5,f=1, i=1;
do
{
f=f i ;
∗
i++;
}
while (i<=n);
System. out . println (f );
}
}

4.4 Estructurasdecontroliterativas 63
Bloque de instrucciones
Expresión
Verdadero
falso
Figura 4.5 Diagramadelainstruccio´ndowhile
4.4.4.
Ciclosanidados
Losciclospuedenanidarse,estopodemosescribirunciclodentrodeotrosciclos.Laformadeanidarbucles
semuestraenlafigura4.6.
Ciclo 1 Ciclo 1
Ciclo 2 Ciclo 2
Bloque de Instrucciones Bloque de Instrucciones
Anidación Valida Anidación Invalida
Figura 4.6 ComoanidarCiclos
Veamosunejemplodeanidardosciclosfor:
public class Anidar
{

64 Cap´ıtulo4 Estructurasdecontrol
public static void main(String [] args)
{
for( int i=0;i<5;i++)
{
for( int j=0;j<5;j++)
{
System. out . print (”(”+ i+”,”+j+”) ”);
}
System. out . println ();
}
}
}
Elresultadoqueproducees:
(0,0) (0,1) (0,2) (0,3) (0,4)
(1,0) (1,1) (1,2) (1,3) (1,4)
(2,0) (2,1) (2,2) (2,3) (2,4)
(3,0) (3,1) (3,2) (3,3) (3,4)
(4,0) (4,1) (4,2) (4,3) (4,4)
El ciclo exterior hace variar la variable i de 0 a 4. El ciclo interior var´ıa 0 j 4. La instruccio´n
≤ ≤
System.out.print(”(-i+”,-j+”)”)imprimelosvaloresdei,jsinavanzaralasiguientel´ınea.Cuandotermina
elbucleinterioravanzamosunal´ınea.
Podemos anidar todo tipo de bucles, respetando siempre que un bucle exterior encierra completamente un
ciclointerior.Nodebenexistirbuclescruzadoscomosemuestraenlafigura4.6.
4.5.
Lectura de secuencias de datos
Generalmente no se lee un solo valor y debemos leer una secuencia de datos. A esto llamamos proceso de
lotes.Supongamosquequeremoshallarelpromediodeunasecuenciadenu´meros.Parahacerposiblee´sto
ingresaremosprimerolacantidaddedatosyluegolosdatos.
5
10 5 80 60 40
Losdatosvienenseparadosporespaciosparahacerposiblequeelme´todonextInt()delaclaseScannerpueda
leerlosmismos.Recordamosqueelpromediosecalculaconlafo´rmula
i=nd
p= i=1 i
n
P
Paraleerestosdatosycalcularelpromedioconstruimoselsiguienteprograma:
import java . util .Scanner;
public class Promedio
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int n = lee . nextInt ();
int s=0, dato;
for( int i=0;i<n; i++)
{

4.5 Lecturadesecuenciasdedatos 65
dato=lee . nextInt ();
s=s+dato;
}
System. out . println (( float )s/n);
}
}
Esto esta´ de acuerdo a la entrada de datos y procesa un solo conjunto de datos. Una posibilidad es que se
tenganqueingresarmuchassecuenciasdelasquecalcularemoselpromedio.Porejemplopodr´ıamosoptar
porvariasopcionesparadefinirlacantidaddesecuencias,Veamostresposibilidades:
1. Primeroespecificarlacantidaddecasosporejemplo:
2
5
10 5 80 60 40
4
90 20 15 80
Hemos anotado en la primera l´ınea la cantidad de secuencias, que son 2, inmediatamente hemos
colocado las dos secuencias como en el ejemplo anterior. La solucio´n viene dada por dos ciclos for
comosemuestraenelprograma:
import java . util .Scanner;
public class Promedio
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int n = lee . nextInt ();
for ( int i = 0; i < n; i++)
{
int m = lee . nextInt ();
int s = 0, dato;
for ( int j = 0; j < m; j++)
{
dato = lee . nextInt ();
s = s + dato;
}
System. out . println (( float ) s / n);
}
}
}
2. Unasegundaopcio´nescolocarunsen˜ueloalfinalqueindiquequehemosllegadoalfinal.Porejemplo
podemoscolocarunceroalfinalparaindicarquenohayma´ssecuenciassobrelasquequeremostrabajar.
Paraestocolocamoslosdatosdepruebacomosigue:
5
10 5 80 60 40
4

66 Cap´ıtulo4 Estructurasdecontrol
90 20 15 80
0
Podemoshacerestodevariasformas:Utilizandolainstruccio´nfor,conlainstruccio´nwhile,ytambie´n
condowhile.Expliquemosprimerocomoaplicarunfor paraestecaso.Nuestraexpresio´ninicialsera´
leerelnu´merodecasosn,luegosie´steesmayoracero,noestamosalfinalyprocesamoselbloquede
instrucciones.Finalizadoelprocesodelbloquedeinstrucciones,leemosotravezelnu´merodecasosy
continuamos.Elprogramasiguientemuestraestalo´gica.
import java . util .Scanner;
public class Promedio
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
for( int n=lee . nextInt ();n>0;n=lee . nextInt ())
{
int s=0, dato;
for( int j=0;j<n; j++)
{
dato=lee . nextInt ();
s=s+dato;
}
System. out . println (( float )s/n);
}
}
}
Pararesolverestoconlainstruccio´nwhile,primeroleemosunvalordenluego,iniciamosunwhilepara
verificarquellegamosalfinal.Cuandoterminaelbloquedeinstruccionesleemoselpro´ximovalorde
n.Estonosdaelco´digosiguiente:
import java . util .Scanner;
public class Promedio
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int n=lee . nextInt ();
while(n>0)
{
int s=0, dato;
for( int j=0;j<n; j++)
{
dato=lee . nextInt ();
s=s+dato;
}
System. out . println (( float )s/n);
n=lee . nextInt ();
}
}
}

4.5 Lecturadesecuenciasdedatos 67
Finalmenteutilizandolainstruccio´ndowhile.Primeroleemoslacantidaddedatosdelprimercasode
prueba.Procesamosycuandollegamosalwhileleemosotravezparasabersihayma´scasosdeprueba.
Elco´digoeselsiguiente:
import java . util .Scanner;
public class Promedio
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
int n;
n=lee . nextInt ();
do
{
int s=0, dato;
for( int j=0;j<n; j++)
{
dato=lee . nextInt ();
s=s+dato;
}
System. out . println (( float )s/n);
}
while ((n=lee . nextInt ())>0);
}
}
3. Laterceraposibilidadesquealfinaleste´ especificadocomonohaymasdatosdeprueba,valedecir,el
finaldelarchivodedatos.Losdatosestara´ndadosas´ı
5
10 5 80 60 40
4
90 20 15 80
Paraestecasorequerimosdeunme´tododelaclaseScanner.Elme´todohasNextquenosindicaquesi
hayma´sdatosdeentradaonohayma´sdatos.Loprimeroquehacemosescolocarunwhilequecontrole
sihayma´sdatosyluegosigueelconjuntodeinstrucciones.Elprogramaescomosigue:
import java . util .Scanner;
public class Promedio
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
while(lee .hasNext())
{
int n=lee . nextInt ();
int s=0, dato;
for( int j=0;j<n; j++)
{
dato=lee . nextInt ();
s=s+dato;
}
System. out . println (( float )s/n);
}

68 Cap´ıtulo4 Estructurasdecontrol
}
}
En este me´todo debemos considerar dos casos, primero si leemos del teclado directamente siempre
se considera que hay ma´s datos en la entrada. Segundo, cuando es un archivo del disco entonces
efectivamenteseterminancuandonohayma´sdatos.
Paraqueseleanlosdatosdesdeunarchivoseprocesadelal´ıneadecomandocomosigue:
java Programa < archivo
El s´ımbolo < indica que la lectura ya no es del teclado y proviene del archivo. Esto se denomina
redireccionarlaentrada.
4.6.
Ejercicios

4.6 Ejercicios 69
4.6.1.
JV-1224Ma´ximodedosnu´meros
Escribaunprogramaqueleadosnu´merosenterosseparadosporunespacioeimprimaelmayor.
Entrada
Laentradaconsistedeunal´ıneacondosnu´merosenterosseparadosporunespacio
Salida
Lasalidaconsistedeunal´ıneaquecontieneelma´ximodelosnu´meros.
Ejemplosdeentrada Ejemplosdesalida
22 44 44

70 Cap´ıtulo4 Estructurasdecontrol
4.6.2.
JV-1225:Ma´ximodetresnu´meros
Escribaunprogramaqueleatresnu´merosenterosseparadosporunespacioeimprimaelma´ximo.
Entrada
Laentradaconsistedeunal´ıneacontresnu´merosenterosseparadosporunespacio.
Salida
Lasalidaconsistedeunal´ıneaquecontieneelma´ximodelosnu´meros
Ejemplosdeentrada Ejemplosdesalida
22 44 -10 44

4.6 Ejercicios 71
4.6.3.
JV-1226:Temperatura
Escribirunprogramaqueleaunnu´meroenteroquerepresentaunatemperaturadadaengradosCent´ıgrados,
yqueleinformesielclimaesca´lido,sihacefr´ıo,osiesta´bien.Suponemosquehacecalorsilatemperatura
essuperiora30grados,queesfr´ıosilatemperaturaesinferiora10grados,yqueesta´ bienlocontrario.Por
otraparte,Adicionalmenteimprimaunal´ıneaquediga,queelaguaaesatemperaturahierve,osecongela.
Sesuponequeelaguahiervealos100gradosysecongelaalos0grados.
Entrada
LaentradaconsisteenunenteroquerepresentalatemperaturaengradosCentigrados.
Salida
Se debe imprimir una o dos l´ıneas, en la primera se debe imprimir: ”hace calor”, ”hace frio”, .esta
bien”dependiendodelcaso,yenlasegundasedebeimprimir”hierve.o”secongela”sifueraelcaso.
Ejemplosdeentrada Ejemplosdesalida
-5 hace frio
se congela

72 Cap´ıtulo4 Estructurasdecontrol
4.6.4.
JV-1372:An˜osBisiestos
Losan˜osbisiestostienen366d´ıas.ysonaquellosquesonmu´ltiplosde4ynoterminancondoscerosyque
despue´sdequitarlosdoscerosdelfinalsondivisiblespor4.Porejemplo1800,y1900nosonan˜osbisiestos,
sinembargoelan˜o2000silofue.
Entrada
Laentradaconsistedenu´merosnaturalesenelrangode1800y9999.
Salida
EnlasalidaescribaunapalabraquedigaSIsifuebisiestoyNOsinofuebisiesto,
Ejemplos
Ejemplo de entrada 1
1800
Ejemplo de salida 1
NO
Ejemplo de entrada 2
2000
Ejemplo de salida 2
SI
Ejemplosdeentrada Ejemplosdesalida
1800 NO

4.6 Ejercicios 73
4.6.5.
JV-1221:TresNu´meros
Escriba un programa que lee tres nu´meros enteros separados por un espacio y los imprima en una l´ınea
separadosporunespacioenformaordenadademenoramayor.
Entrada
Laentradaconsistedetresnu´merosenterosseparadosporunespacio.
Salida
Lasalidaconsistedelosnu´merosimpresosdemenoramayor.
Ejemplosdeentrada Ejemplosdesalida
3 1 2 1 2 3

74 Cap´ıtulo4 Estructurasdecontrol
4.6.6.
JV-1373:Clasificacio´ndeCaracteres
Escribaunprogramaqueleaunaletra,ydigasiestaletraesminu´scula,o´ mayu´scula.Tambie´ndebeindicar
siesunavocaloconsonante.
Paraleeruncaracterdeltecladoseutilizalasiguienteinstruccio´n:
charc=(char)System.in.read();
Ejemplos
Ejemplo de entrada 1
a
Ejemplo de salida 1
minuscula
vocal
Ejemplo de entrada 2
X
Ejemplo de salida 2
mayuscula
consonante
Entrada
Entrada
Laentradaconsistedeunaletra.
Salida
Enlasalidaescribasiesunaletraminu´sculaomayu´scula.Enotral´ıneaescribasiesvocaloconsonante.
Ejemplosdeentrada Ejemplosdesalida
a minuscula
vocal

4.6 Ejercicios 75
4.6.7.
JV-1374:Intervalos
Escriba un programa tal que dados dos inte´rvalos, calcule el inte´rvalo que corresponde a su interseccio´n o
indicasiesta´ vac´ıo.
Entrada
La entrada consiste de cuatro enteros a1,a2,b1,b2 que representan los inte´rvalos [ a1 , b1 ] y [ a2 , b2 ] .
Asumaquea1 a2yb1 b2.
≤ ≤
Salida
Imprima[]silainterseccio´nesvac´ıao[x,y]silainterseccio´nnoestavac´ıa.
Ejemplosdeentrada Ejemplosdesalida
20 30 10 40 [20,30]

76 Cap´ıtulo4 Estructurasdecontrol
4.6.8.
JV-1249:Primerosnu´meros
Entrada
Laentradaconsistedeunnu´meroenteroN.
Salida
Lasalidaconsisteenlosnu´merosdesdeen0hastaN.Cadaunoenunal´ınea
Ejemplosdeentrada Ejemplosdesalida
5 0
1
2
3
4
5

4.6 Ejercicios 77
4.6.9.
JV-1247:Nu´merobinarioreverso
Escribaunprogramaqueleeunenteroeimprimesurepresentacio´nbinariaenformareversa.
Entrada
Laentradaconsistedeunnu´meroenteronatural
Salida
Imprimalarepresentacio´nbinariaenformareversaconelnu´merodecerosalasizquierdacomoserequiera
Ejemplosdeentrada Ejemplosdesalida
16 00001

78 Cap´ıtulo4 Estructurasdecontrol
4.6.10.
JV-1248:Nu´merosarmo´nicos
Losnu´merosarmo´nicossedefinencomo:
1 1 1 1
H = + + ......+
n
1 2 3 n
DondeH eseln-simonu´meroarmo´nico.
n
Entrada
Laentradaconsisteenunnu´mero”n”.
Salida
Imprimaeln-simonu´meroarmo´nico,con4decimalesdeprecisio´n.
Ejemplosdeentrada Ejemplosdesalida
2 1.5000

4.6 Ejercicios 79
4.6.11.
JV-:1289: Lectura1
Se tiene una lista de nu´meros y te piden hallar la suma de los mismos. Se sabe que la suma no excede un
nu´meroentero.
Sugerencia
Pararecorrertodosloscasosdepruebasesuguiereusar
for( N=leer.nextInt(),i=0;i<N;i++){
//Codigo
}
Entrada
Laprimeral´ıneacontieneunnu´meroTqueindicaelnu´merodecasosdeprueba0 T 100.Cadacaso
≤ ≤
de prueba consiste de dos l´ıneas, la primera l´ınea tiene un numero M (0 M 1000) que representa la
≤ ≤
cantidaddenu´merosquehayqueleer.Lasegundal´ıneacontienelosMnu´merosseparadosporunespacio.
Salida
Porcadacasodepruebaescritaenunal´ınealasumadelosnu´meros.
Ejemplosdeentrada Ejemplosdesalida
3 10
4 40
1 2 3 4 5
10
9 8 7 6 5 4 3 2 1 -5
5
-1 -3 5 3 1

80 Cap´ıtulo4 Estructurasdecontrol
4.6.12.
JV-1290:Lectura2
Se tiene una lista de nu´meros y te piden hallar la suma de los mismos. Se sabe que la suma no excede un
nu´meroentero.
Sugerencia:
Para leer un caso de prueba use
while ((n=leer.nextInt()) != 0)
Entrada
La entrada consiste de mu´ltiples casos de prueba. La primera l´ınea contiene un nu´mero N que indica el
nu´mero de casos de prueba. Cada caso de prueba consiste de una secuencia que viene en una l´ınea con
nu´merosseparadosporunespacio.Todaslassecuenciasterminanconunnu´merocero.
Salida
Porcadacasodepruebaescribaenunal´ınealasumadelosnu´meros.
Ejemplosdeentrada Ejemplosdesalida
3 10
1 2 3 4 0 40
9 8 7 6 5 4 3 2 1 -5 0 5
-1 -3 5 3 1 0

4.6 Ejercicios 81
4.6.13.
JV-1291:Lectura3
Se tiene una lista de nu´meros y te piden hallar la suma de los mismos. Se sabe que la suma no excede un
nu´meroentero.
Sugerencia:
Para leer todos los casos de prueba use
while (leer.hasNext())
Entrada
Laentradaconsistedemu´ltiplescasosdeprueba.Laentradaterminacuandonohayma´scasos,esdecirfin
de archivo. Cada caso de prueba consiste de una secuencia que viene en una l´ınea con nu´meros separados
porunespacio.Todaslassecuenciasterminanconunnu´merocero.
Salida
Porcadacasodepruebaescribaenunal´ınealasumadelosnu´meros.
Ejemplosdeentrada Ejemplosdesalida
1 2 3 4 0
9 8 7 6 5 4 3 2 1 -5 0
-1 -3 5 3 1 0

82 Cap´ıtulo4 Estructurasdecontrol
4.6.14.
JV-1292:Lectura4
Se tiene una lista de nu´meros y te piden hallar la suma de los mismos. Se sabe que la suma no excede un
nu´meroentero.
Sugerencia:
Para recorrer todos los casos de prueba se siguiere usar
while ((M=leer.nextInt())>0)
Entrada
La entrada consiste de mu´ltiples casos de prueba. Cada caso de prueba consiste de dos l´ıneas, la primera
l´ıneatieneunnu´meroMquerepresentalacantidaddenu´merosquehayqueleer.Lasegundal´ıneacontiene
losMnu´merosseparadosporunespacio.LoscasosdepruebaterminancuandoMescero.
Salida
Porcadacasodepruebaescribaenunal´ınealasumadelosnu´meros.
Ejemplosdeentrada Ejemplosdesalida
1 2 3 4 0
9 8 7 6 5 4 3 2 1 -5 0
-1 -3 5 3 1 0

4.6 Ejercicios 83
4.6.15.
JV-1250:Validarfechas
Se le pide escribir un programa para validar fechas del calendario Gregoriano. Es decir e´l que utilizamos
comu´nmente. Los an˜os bisiestos tienen 366 d´ıas. y son aquellos que son mu´ltiplos de 4 y no terminan con
dosceros,o´ quedespue´sdequitarlosdoscerosdelfinalsondivisiblespor4.Porejemplo1800,y1900no
sonan˜osbisiestos,sinembargoelan˜o2000silofue.
Entrada
Laentradaconsistedevariasl´ıneas.Laprimeral´ıneacontieneunnu´meroNqueindicacuantasfechashay
queverificar.LuegosiguenNlineasconlasfechasaverificar.Cadal´ıneacontienetresnu´merosenterosque
representaneld´ıa,mesyan˜orespectivamente.
Salida
EnlasalidaimprimaFechacorrectasilafechaescorrecta,oporelcontrarioFechaincorrecta
Ejemplosdeentrada Ejemplosdesalida
2 Fecha correcta
30 11 1971 Fecha incorrecta
29 2 2001

84 Cap´ıtulo4 Estructurasdecontrol
4.6.16.
JV-1018:OperadoresRelacionales
Algunos operadores verifican la relacio´n entre dos valores y estos operadores se denominan operadores
relacionales. Dado dos valores nume´ricos su trabajo es solamente determinar la relacio´n entre ellos (i) El
primeroesmayorqueelsegundo(ii)Elprimeroesmenorqueelsegundoo(iii)Elprimeroyelsegundoson
iguales.
Entrada
Laprimeral´ıneadelarchivodeentradaesunnu´meroentero(t<15),queindicacuantosparesdenu´merosse
tieneenlaentrada.Cadaunadelassiguientestl´ıneas,contienedosenterosayb( a , b <1000000001).
k k k k
Salida
Para cada l´ınea de entrada se produce una l´ınea de salida. Esta l´ınea contiene alguno de los siguientes
operadoresrelacionales✮✮”,✭✭.o-”,loscualesindicalarelacio´napropiadaentrelosdosnu´meros.
Ejemplosdeentrada Ejemplosdesalida
3 <
10 20 >
20 10 =
10 10

4.6 Ejercicios 85
4.6.17.
JV-1384:Fana´ticodelrefresco
Juanesfana´ticodelrefresco,peronotienesuficientedineroparacomprarrefrescos.Lau´nicaformalegalque
tienedeadquirirma´srefrescoesjuntarlasbotellasvac´ıasycambiarlasporma´srefresco.Adicionalmentea
lasqueconsumerecolectabotellasenlacalle.
Input
Laentradadedatossontresnu´merose,f,ccone < 1000querepresentaelnu´merodebotellasvac´ıasque
posee,f representaelnu´merodebotellasquehallo´ enlacallef <1000.crepresentaelnu´merodebotellas
vac´ıasrequeridasparaadquirirunrefresco.Laentradaterminacuandonohayma´sdatos.
Output
Escribaparacadacasodepruebacuantosrefrescospudotomarenesed´ıa.Cadanu´merodebeimprimirseen
unal´ınea.
Ejemplosdeentrada Ejemplosdesalida
9 0 3 4
5 5 2 9

86 Cap´ıtulo4 Estructurasdecontrol
4.6.18.
JV-1385:PuertasVaive´n
Todoshemosvistolaspuertasconvaive´nantes,talvezenlaentradadeunacocina.Echaunvistazoalafigura
deabajoparadejarlascosasclaras.Estapuertaconbisagrasenparticular,funcionacomosigue:Laposicio´n
de reposo es la l´ınea continua , la puerta se inserta en un extremo, y se balancea creando un a´ngulo (en la
imagen, corresponde al primer swing. Luego, cuando se libera la puerta, se desliza hacia el otro lado (esto
semuestraenlaimagencomosegundoswing).Peroestavez,ela´nguloqueoscilasereduceaunafraccio´n
conocidadela´nguloanterior.Luego,seinvierteladireccio´ndenuevoy,unavezma´s,ela´nguloreducidopor
lamismafraccio´n.Unavezqueela´ngulosereducea5,0gradosomenos,lapuertanooscilama´s,sinoma´s
bien,vuelvealaposicio´n”dedescanso”.
Figura 4.7 Oscilacio´ndelapuertavaive´n
Crear una programa que dado un a´ngulo inicial a desplazarse y una reduccio´n y devuelve un entero
correspondientealnu´merodevecesquelapuertasebalanceaantesdellegaralreposo.
Por ejemplo si se desplaza 50 grados y se reduce en 2 cada vez. Entonces al soltar la puerta el a´ngulo
inicial se ve reducido de (1/2) (50) = 25 grados en el primer vaive´n. En este punto, la puerta debe
∗
revertir la direccio´n, y el oscilara´ a trave´s de un a´ngulo de (1/2) (25) = 12,5 grados. Continuando de
∗
esta manera, la puerta se girara´ una vez ma´s a trave´s de (1/2) (12,5) = 6,25 grados, y luego a trave´s
∗
de (1/2) (6,25) = 3,125 grados. En este punto, la puerta se va a la posicio´n de reposo. Por lo tanto, la
∗
respuestacorrectaesde4,yaquelapuertatomo´ 4cambiosantesdellegaraldescanso.
Input
La entrada consiste de varios casos de prueba cada uno en una l´ınea. Cada caso de prueba consiste de
dos nu´meros enteros separados por un espacio. El primero corresponde al desplazamiento d de la puerta
0 d 90.Yelsegundoalareduccio´nxencadaoscilacio´n0 x 10.Laentradaterminacuandono
≤ ≤ ≤ ≤
hayma´sdatos.
Output
Lasalidaesta´ dadaporunnu´meroenteroenunal´ıneaquerepresentaelnu´merodeoscilacionesquehara´ la
puerta.

4.6 Ejercicios 87
Ejemplosdeentrada Ejemplosdesalida
50 2 4
45 6 2
23 3 2
3 3 0

88 Cap´ıtulo4 Estructurasdecontrol
4.6.19.
JV-1263:Adivinanzas
Unjuegodeadivinanzasmuypopularessupongaelnu´mero,dondeunapersonaseleccionaunnu´meroenun
rangoconocido,yotrapersonaintentadescubrirquenu´meroes.Despue´sdecadaintento,laprimerapersona
revelasilasuposicio´neracorrecta,demasiadoalta,odemasiadobaja.
Muy pronto uno aprende que la mejor estrategia es suponer el nu´mero medio entre los cuales au´n no han
sido descartados. Si no existe un u´nico nu´mero medio, entonces existen dos nu´meros para seleccionar. En
esecaso,nosotrosseleccionamoselma´spequen˜odeesosnu´meros.
Elalgoritmosepuededescribiras´ı:
extremo inferior y limite superior
Repetir
x = ( el extremo inferior + el lı´mite superior )/2
(redondee hacia abajo si es necesario)
Haga x su suposici´on
Si x es demasiado baja, establezca extremo inferior a x+1
Si x es demasiado alta, establezca lı´mite superior a x-1
Hasta que x sea correcto
Por ejemplo, suponga que los l´ımites inferior y superior son 1 y 9 , respectivamente. El valor medio es 5.
Siestoesdemasiadobajo,losnuevosl´ımitesseconviertenen6y9.Esterangocontienecuatronu´meros,y
como no existe ningu´n nu´mero medio u´nico. De los dos nu´meros en el centro que son 7 y 8 escogemos el
ma´spequen˜odee´stosquees7,as´ınuestrasuposicio´npro´ximaentoncesseconvierteen7.
Construya un programa que permita leer el l´ımite superior del rango (el extremo inferior siempre es 1), y
el nu´mero seleccionado por la primera persona. El programa debera´ devolver un entero que representa el
nu´merototaldeintentosrequeridoporlasegundapersonaparaadivinarelnu´merocorrecto.
Input
La entrada consiste de varios casos de prueba. Cada caso de prueba consiste de dos nu´meros el nu´mero
superior1 s 1000yelnu´meroescogido1 e s.Laentradaterminacuandonohayma´sdatos.
≤ ≤ ≤ ≤
Output
Por cada caso de prueba escriba en la salida un solo nu´mero que indica el m´ınimo numero intentos para
adivinarelnu´meroescogido.
Ejemplosdeentrada Ejemplosdesalida
9 6 3
1000 750 2
643 327 7
157 157 8
128 64 1

4.6 Ejercicios 89
4.6.20.
JV-1266:Polinomios
Sedeseaunprogramaquepuedaevaluarpolinomiosdelaforma:a xn+an−1xn−1+an−2xn−2......a .
1 2 3 n
Porejemplosiqueremosevaluarpolinomio1x2+2x+3conx=1tomaelvalorde6
Input
En la entrada existen varios casos de prueba. La primera l´ınea tiene el valor 0 M 20 que es el nu´mero
≤ ≤
de elementos del polinomio. Separada por un espacio esta´ el nu´mero 0 v 50 que es donde queremos
≤ ≤
evaluarelpolinomio.
Lassiguientesl´ıneassonloscoeficientesdelpolinomio.Laentradafinalizacuandonohayma´svalores.
Output
Porcadacasodepruebaimprimaunal´ıneaconunnu´meroquerepresentaevaluarelpolinomioenelpunto
dado.
Ejemplosdeentrada Ejemplosdesalida
3 1 6.0
1 2 3 9.0
4 2 31.0
1 0 0 1 40.0
4 3
1 0 1 1
4 3
1 1 1 1

90 Cap´ıtulo4 Estructurasdecontrol
4.6.21.
JV-1444:Paresdeunos
Losnu´merosensurepresentacio´nbinariaesta´nformadosporunosyceros.Sequiereconocercuantaspares
deunosseguidosexistenenunnu´mero.Porejemploelnu´mero7enbinarioes111yexisteunpar.Elnu´mero
3tieneunapareja.Elnu´mero15esel1111ytienedospares.Elnu´mero10decimalnotieneparesdeunos.
Dadounnu´merodecimalmenora225contarcuantosparesdeunosexistenensurepresentacio´nbinaria.
Entrada
La entrada consiste de varios casos de prueba y termina cuando no hay ma´s datos. Cada caso de prueba
consisteenunnu´merodecimalmenora225.
Salida
Escribaenlasalidaelnu´merodeparesdeunosquetieneelnu´mero.
Ejemplosdeentrada Ejemplosdesalida
3 1
10 0
15 2
20 0
255 4

5
Cadenas
5.1.
Definicio´n
Se dice cadenas a las secuencias de texto (caracteres) con las que se quiere trabajar. Todos estos textos
generalmenteesta´nenascii.Unopuedecrearsupropiarepresentacio´n,pero,paramostrarporpantalladebe
estar en un conjunto de caracteres definido en el sistema. En el espan˜ol, es ascii, con extensiones para los
caractereslatinosysedenominalatin-1enWindowseiso-8859-15enLinuxyotrossistemasoperativos.En
javasedenominanStringsypertenecenalaclaseString.
Comovenoesuntipoba´sico,esunaclase.Porlotanto,sedefinecomoclaseytienenme´todosparatrabajar
conella.Lasintaxisdejavaes:
String nombre="cadena";
La definicio´n se la comienza con el nombre de la clase que es String, luego el nombre de la variable y el
contenidoeselconjuntodecaracteresencerradoentrecomillas.Porejemplo:
String saludo="Hola";
5.2.
Recorrido de la cadena
Las cadenas se pueden ver como un conjunto de caracteres uno a continuacio´n del otro. El nombre de la
cadenarepresentaladireccio´ndememoriadondeseencuentranloscaracteresqueconformalacadena.Por
estarazo´nnoesposibleaccederdirectamenteasusvaloresyserequiereutilizarlosme´todosdelaclase.
Consideremoslasiguientedefinicio´n:
Stringsaludo=”Hola”;
Stringsaludo2=saludo;
LoquesehizoprimeroesdefinirlacadenasaludoqueapuntaaltextoHola,segundoseasignoaladireccio´n
de la cadena ”Hola” al nombre saludo2. Esto significa que solo existe un ”Hola”, cualquier cambio en
saludoesuncambioensaludo2.
Ahora si comparamos saludo == saludo2 el resultado es verdadero porque ambos apuntan a la misma
cadena.
Sideseamostenerdoscadenas”Hola”esnecesariodefinircomosigue:
String saludo="Hola";
String saludo2=new String("Hola");
Ahorasicomparamossaludo==saludo2elresultadoesfalsoporqueambosapuntanadiferentescadenas.
Pararecorrerunacadenasetieneelme´todocharAT(posicion).Vemoslacadena”HOLA”.
91

92 Cap´ıtulo5 Cadenas
H O L A
Posicio´n 0 1 2 3
Paramostrartodaunacadenaenpantallatenemoslainstruccio´nquevimos:
System.out.print(cadena)
Siqueremosmostrarlamisma,cara´cterporcara´cter,utilizamoscharAt.Porejemploparamostrarlacadena
saludorecorremoslacadenaconunforcomosigue:
String saludo="Hola";
for (int i = 0; i< 4; i++)
System.out.print(saludo.charAt(i));
5.3.
M´etodos de la clase cadena
Laclasecadenatienevariosme´todosdelosquedescribimoslosma´sutilizados:

5.3 Me´todosdelaclasecadena 93
Me´todo Descripcio´n Resultado
charAt(int) Devuelveelcara´cterubicadoenlapo- uncara´cter
sicio´n
compareTo(str) Comparalacadenaconstr 0cuandosoniguales,negativo
siesmenorypositivosiesma-
yor
compareToIgnoreCase(str) Compara la cadena con str tomando 0cuandosoniguales,negativo
todas las letras como mayu´sculas y siesmenorypositivosiesma-
minu´sculascomoiguales yor
concat(str) concatenalacadenaconstr unacadena
contains(str) Buscasiexistelacadenastr verdaderoofalso
endsWith(str) Verificasilacadenaterminaconstr verdaderoofalso
equals(str) Comparasidoscadenassoniguales verdaderoofalso
equalsIgnoreCase(str) Compara si dos cadenas son igua- verdaderoofalso
les considerando las mayu´sculas y
minu´sculascomoiguales
indexOf(str) Busca la posicio´n donde comienza la devuelvelaposicio´no-1sino
cadenastr existe
indexOf(str,int) Busca despue´s del ´ındice int la posi- devuelvelaposicio´no-1sino
cio´ndondecomienzalacadenastr existe
lastIndexOf(str) Busca la u´ltima posicio´n donde co- devuelvelaposicio´no-1sino
mienzalacadenastr existe
lastIndexOf(str,int) Busca despue´s del ´ındice int la u´lti- devuelvelaposicio´no-1sino
maposicio´ndondecomienzalacade- existe
nastr
length() Retornaeltaman˜odelacadena unentero
replace(char1,char2) Reemplazatodosloscaractereschar1 cadena
porchar2
startsWith(str) Indicasilacadenacomienzaconstr verdaderoofalso
startsWith(str,int) Indica si la cadena comienza con str verdaderoofalso
despue´sdel´ındiceint
substring(int) Obtiene la cadena desde la posicio´n cadena
hastaelfinaldelacadenaint
substring(int,int) Obtiene la cadena desde la posicio´n cadena
inthastalaposicio´nint
toLowerCase() Convierte todas las letras a minu´scu- cadena
las
toUpperCase() Convierte todas las letras a mayu´scu- cadena
las
Paraejemplificarelusodelosme´todosdescritosconsideremoslassiguientesdefiniciones:
String cad1 = "AbCdEf";
String cad2 = "aBcDeF";
String Cad3 = "abcabcabc";

94 Cap´ıtulo5 Cadenas
System.out.println(cad.charAt(0));daA
System.out.println(cad1.compareTo(cad2));da 32
−
System.out.println(cad1.compareToIgnoreCase(cad2));da0soniguales
System.out.println(cad1.concat(cad3));daAbCdEfabcabcabc
System.out.println(cad3.contains(”ab”));datrue
System.out.println(cad3.endsWith(”ab”));dafalse
System.out.println(cad3.startsWith(”ab”));datrue
System.out.println(cad3.indexOf(”bc”));da1
System.out.println(cad3.indexOf(”bc”,3));da4
System.out.println(cad3.substring(2,5));dacab
System.out.println(cad3.lastIndexOf(”bc”));da7
System.out.println(cad3.replace(‘a’,‘x’));daxbcxbcxbc
System.out.println(cad1.toLowerCase());daabcdef
System.out.println(cad3.length());da9
5.4.
Lectura del teclado
UtilizandolaclaseScannersetienenlossiguientesme´todosparacadenas
Me´todo Descripcio´n
next() Leelossiguientescaracteresdelimitadosporespacioylosalmacenaenunacadena
nextLine() Leetodaunal´ınea,noseparaporespacios
hasNextLine() Preguntasihayunasiguientel´ınea
hasNext() Preguntasihaymascaracteresenlaentrada
Veamosalgunosejemplosconsiderandolaentradacomosigue:
la casa
de la escuela
es
Elsiguienteco´digo
Scanner lee = new Scanner(System.in);
String cad1 = lee.next();
String cad2 = lee.next();
String cad3 = lee.next();
hara´ que:
cad1 = "la";
cad2 = "casa";
cad3 = "de";

5.5 ConvertirdecadenaaInteger 95
Sileemosporl´ıneas:
Scanner lee = new Scanner(System.in);
String cad1 = lee.nextLine();
String cad2 = lee.nextLine();
String cad3 = lee.nextLine();
hara´ que:
cad1 = "la casa";
cad2 = "de la escuela";
cad3 = "es";
Ahorasi
Scanner lee = new Scanner(System.in);
String cad1 = lee.next();
String cad2 = lee.next();
String cad3 = lee.nextLine();
hara´ que:
cad1 = "la";
cad2 = "casa";
cad3 = "";
Laterceralecturaquedo´ enblancoporqueloquesehizoesleerhastaelfinaldelal´ıneaynoexist´ıanma´s
caracteres.Elme´todonextLine()leedesdelaposicio´nactualhastaelfindel´ınea.Encambioelme´todonext
saltaloscaracteresdefindel´ınea.
5.5.
Convertir de cadena a Integer
Supongamosquehemosle´ıdounnu´meroenteroconelme´todonext().Enestemomentotenemosunavariable
de tipo String que contiene un nu´mero. Para convertir este a un nu´mero entero utilizamos la instruccio´n
Integer.parseInt(cadena).Elresultadoseraunnu´meroentero.Latablasiguientemuestracomoconvertir
decadenaadiferentestiposdedatos.
Integer.parseInt Convertirdecadenaatipoint
Double.parseDouble Convertirdecadenaatipodouble
Float.parseFloat Convertirdecadenaatipofloat
Long.parseLong Convertirdecadenaatipolong
Silacadenaaconvertiresta´ enunabasediferentealadecimal,porejemploenbinario,podemosutilizarun
segundopara´metroparaespecificarlabase.PorejemploInteger.parseInt(”101”,2)dacomoresultado5.De
estaformasepuedeincorporarunnu´meroencualquierbase.
Como ejemplo construyamos un programa para convertir el nu´mero 1234567 de base octal a decimal y
binario.Paraconvertiradecimalescribimoselco´digosiguiente:
int i = Integer.parseInt("1234567",8);

96 Cap´ıtulo5 Cadenas
yparallevarabinario:
System.out.println(Integer.toBinaryString(i));
quepuedeverificarqueproducelosresultados342391endecimaly1010011100101110111enbinario.
5.6.
Manejo de excepciones
Que ocurre si el dato de entrada tiene un error, por ejemplo Integer.parseInt(”12ab”) o los caracteres no
corresponden a la base especificada. El resultado sera´ un error NumberFormatException. El lenguaje Java
nos obliga a que el programa haga las previsiones necesaria para tratar con e´stos y otros errores. Esto se
denominamanejodeexcepciones.
Existendostiposdeformasdemanejarlasexcepciones.Laprimeraesladedecidirnohacernadayhacer
queelprogramaarrojeelerror.Estoserealizacolocandounclau´sulathrowsenelme´todo.Siseproduceel
erroreljavaseencargara´ demostrarelerror.Lasintaxisescomosigue:
public static void main(String[] args)
throws NumberFormatException{
La segunda alternativa es que uno se preocupe de manejar el error, para esto, se utiliza una secuencia de
instruccionestryycatch.Lainstruccio´ntryespecifica:intentehacerlasinstruccionesinclu´ıdasenelbloque,
sidaerrorpasaalbloquecatch.Lasintaxises:
try {
instrucciones
}
catch (excepci´on variable) {
manejo de error
}
Expliquemoscomocontrolarelerroralconvertirunnu´meroalmacenadoenunacadenaaunavariableentera.
Considereelprogramasiguiente:
import java . util .Scanner;
public class TryCatch
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
String cad1 = lee . nextLine ();
int i ;
try
{
i = Integer . parseInt (cad1);
}
catch (NumberFormatException n)
{
System. out . println (”Error ”+n);
i=0;
}
System. out . println (i );

5.7 Comoprocesarunal´ıneadetexto 97
}
}
El flujo normal es cuando ingresa al bloque de instrucciones del try. El bloque de instrucciones del catch
trataelerror.Primerocatch(NumberFormatExceptionn)especificaelnombredelaexcepcio´nquevamosa
manejar.Lavariablenindicadondeserecibira´ eltextodelmensajedeerror.Enelejemplodelcasodeerror
pusimosi=0yadema´smostramoselerror.
5.7.
Como procesar una l´ınea de texto
En muchas ocasiones se quiere procesar una l´ınea de texto, por ejemplo separar por palabras que vienen
separadas por espacios. Este tipo de palabras se denominan tokens. Supongamos que tenemos cad1 = ”la
escuela esta de fiesta” para separar por palabras, podemos usar la clase Scanner otra vez. Definimos una
variabledetipoScannerydecimosquelaentradaescad1enlugardeSystem.in.Despue´susamostodoslos
me´todosdelaclaseypodemosresolverelproblema.Elejemplosiguientemuestracomopodemosimprimir
cadapalabradecad1enunal´ınea.
import java . util .Scanner;
public class Divide
{
public static void main(String [] args) throws NumberFormatException
{
String cad1 = ”la escuela esta de fiesta ”;
Scanner lee = new Scanner(cad1 );
while (lee .hasNext())
{
System. out . println (lee . next ());
}
}
}
5.8.
Ejemplos de aplicacio´n
1. Consideremosloscelularesylosnombresqueescribimosporelteclado.Eltecladotiene9botonesde
loscualestienennu´meros,8tieneasignadasletras,comosemuestra:
ABC DEF
GHI JKL MNO
PQRS TUV WXYZ
Elproblemaconsisteenleerunnombreeimprimirlosnu´merosquesedebenapretarparaescribireste
nombre. Pararesolver elproblema, requerimos unmecanismo pararecorrer todos los elementos dela
cadena ingresada, una seccio´n de co´digo para determinar a que nu´mero corresponde el cara´cter, y un
procesodeconcatenacio´nparaarmarlarespuesta.
Lacadenalarecorremosconunfor,ell´ımitesehallaconelme´todolength(),loscaracteresseobtienen
con charAt. Las instrucciones if else hallamos el nu´mero que le corresponde. La concatenacio´n la

98 Cap´ıtulo5 Cadenas
hicimosconeloperador+.Elco´digoquesemuestrasoloconsideraletrasmayu´sculas.Paraquetrabaje
conletrasminu´sculaspodemosutilizarelme´todotoUpperString,paraprimerollevartodoamayu´sculas.
Elco´digoresultantees:
import java . util .Scanner;
public class Eje1
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
while (lee .hasNext())
{
String nombre = lee . next ();
String resp=””;
for ( int i=0; i < nombre. length (); i++)
{
if (nombre.charAt(i)<=’C’)
resp=resp+”2”;
else if (nombre.charAt(i)<=’F’)
resp=resp+”3”;
else if (nombre.charAt(i)<=’I ’)
resp=resp+”4”;
else if (nombre.charAt(i)<=’L’)
resp=resp+”5”;
else if (nombre.charAt(i)<=’O’)
resp=resp+”6”;
else if (nombre.charAt(i)<=’S’)
resp=resp+”7”;
else if (nombre.charAt(i)<=’V’)
resp=resp+”8”;
else if (nombre.charAt(i)<=’Z’)
resp=resp+”9”;
}
System. out . println (resp );
}
}
}
Ejemplo de entrada
UMSA
Ejemplo de salida
8672
2. Supongamosquequeremoscontarcuantasvecesserepitelaprimerapalabraenunal´ıneadetexto.Para
estoleemoslaprimerapalabrayguardamose´staparacompararcontodaslassiguientes.Estosehace
conelme´todoequals.Parasabersillegamosalfinaldelal´ıneausamoselme´todohasNext.Veamosel
co´digo

5.8 Ejemplosdeaplicacio´n 99
import java . util .Scanner;
public class Eje2
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
while (lee .hasNextLine ())
{
int cont=1;
String l=lee . nextLine ();
Scanner palabra = new Scanner(l );
String p1=palabra . next ();
while (palabra .hasNext())
{
String p2=palabra . next ();
if (p1. equals(p2))
cont++;
}
System. out . println (cont );
}
}
}
EnesteprogramahemosutilizadodosflujosdeentradaconScanner.Elprimerflujosecreaunasolavez
paraleerl´ıneaal´ıneadelteclado.Elsegundosecreacadavezqueleemosunacadenaparahacerrecorrer
todaslaspalabrasdelal´ınea.Elcontadorcomienzaenunoquecorrespondealaprimerapalabra.
Ejemplo de entrada
hola la hola cosa
Ejemplo de salida
2
3. Sequierebuscarelprimertextoquediga”error”,puedeserunapalabraseparadaporespaciosono.La
bu´squedaserealizaconelme´todoindexOf cuyoresultadoesunenteroqueindicalaposicio´ndondese
inicialacadena.Cuandoesnegativoindicaquenoencuentrae´stacadena.Elme´todosubstringpermite
obtener la primera parte del texto y tambie´n la segunda mitad. Concatenando ambas se obtiene una
cadenadondeseelimino´ lapalabra”error”.
import java . util .Scanner;
public class eje3
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
while (lee .hasNextLine ())
{
String l=lee . nextLine ();
int inicio=l .indexOf(” error ”);
if (inicio >=0)
l=l . substring (0, inicio 1)+l . substring ( inicio +5);
−
System. out . println (l );
}

100 Cap´ıtulo5 Cadenas
}
}
Ejemplo de entrada
abcerrordef
Ejemplo de salida
abcdef
5.9.
Ejercicios

5.9 Ejercicios 101
5.9.1.
JV-1229:CompararPalabras
Escribaunprogramaqueleadospalabraseimprimaelsigno¡(menorque),¿(mayorque)o=(igualque)de
acuerdoalordenlexico´grafo.
Entrada
La entrada consiste de dos palabras a, b con caracteres en minu´sculas, en una sola l´ınea, separadas por un
espacio.
Salida
Imprimaunal´ıneaindicandosia<b,a>boa=b.
Ejemplosdeentrada Ejemplosdesalida
anna xavier anna < xavier

102 Cap´ıtulo5 Cadenas
5.9.2.
JV-1279:CifradoCe´sar
EscribaunprogramaquecodifiquemensajesconelcifradodeCe´sar.Estecifradoloutilizo´ JulioCe´sarpara
comunicarseconsusgenerales.
DadaunaconstanteK,cadaletradelmensajeoriginalseremplazaporunaletraqueesta´ alfabeticamenteK
posicionesaladerecha,enformacircularsipasalau´ltimaletradelalfabeto.
PorejemplosiK=5debemoscambiaraporf,bporg,...yzpore.
Entrada
Laentradaconsistedevarioscasosdeprueba.Cadacasodepruebacomienzaconunnu´meronaturalk >0,
seguidodesololetrasminu´sculas.Existeunseparadordepalabrasperonounespacio.Elseparadorpuede
seruncaracterquenoseaunaletraminu´scula.
Salida
Paracadacasodepruebaescribaunal´ıneaconeltextocifradoenmayu´sculas.Reemplacelosguionesbajos
porespacio.Dejeloscaracteresdeseparacio´ndepalabrassincambio.
Ejemplos de entrada
1 i_am_an_example
22 veni,vidi,vinci
26000031 yzznhzzn-eznczo-wjiz-yjnzaz_ypqzhv-zidozhjnn
Ejemplos de salida
J BN BO FYBNQMF
RAJE,REZE,REJYE
DEESMEES-JESHET-BONE-DOSEFE DUVEMA-ENITEMOSS

5.9 Ejercicios 103
5.9.3.
JV-1012:Pal´ındromeExtendido
Una cadena pal´ındrome, es una cadena que se lee igual cuando es invertida. Por ejemplo ORURO, ABBA
sonpal´ındromes,peroABBnoloes.
En este problema tu´ debes agregar caracteres a la derecha del string dada y convertirla en pal´ındrome
(Obviamentesiyaespal´ındromenoesnecesariohacernadamas).
Entrada
EntradaterminaraconelstringEND,cadal´ıneatendra´ unstringnovac´ıodeletrasminu´sculas.Lalongitud
delacadenasera´ menora100000.
Salida
Paracadacasodepruebaimprimirelpal´ındromedelstringdado.
Ejemplosdeentrada Ejemplosdesalida
aaaa aaaa
abba abba
amanaplanacanal amanaplanacanalpanama
xyz xyzyx
END

104 Cap´ıtulo5 Cadenas
5.9.4.
JV-1006:CadenaBailarina
Unacadenasellamabailarinasiysolosilaprimeraletraesmayu´sculaycadaunadelasdema´sletraseslo
opuestoalaanteriorletra(mayu´scula,minu´scula,mayu´scula,minu´scula,...,etc.).
PorejemploAbCdesunacadenabailarina,laprimeraletraesAmayu´scula,lasegundaletraesbminu´scula,
lasiguienteletraesCmayu´sculayporultimodesminu´scula.
Entrada
La entrada consiste en un entero T nu´mero de casos de prueba, seguido por T+1 l´ıneas, cada una contiene
unacadena,puedeserqueestevac´ıa.
Salida
ImprimirT+1l´ıneasquecontienenlascadenasbailarinas.
Ejemplosdeentrada Ejemplosdesalida
5 O
o AaAaBbBbAaAa
aaaabbbbaaaa ReTwEeTeD
Retweeted LiKe Si ReSoLvIsTe El PrObLeMa
Like si resolviste el problema A
A S d FfD aA sDs
s d ffd aa sds

5.9 Ejercicios 105
5.9.5.
JV-1330:RotandoCadenas
Definimosunarotacio´naladerechadeunacadenaScomotomarelu´ltimocaracterdelacadenayllevarlo
al inicio. Por ejemplo dada la cadena ”qwerty”, una rotacio´n a la derecha dara´ la cadena ”yqwert”, dos
rotacionesaladerechadara”tyqwer”,tresrotacionesaladerecha”rtyqwe”,etc.
Entrada
La cadena S y un nu´mero entero R que representa el nu´mero de rotaciones a la derecha a realizar sobre la
cadenaS.Snotendra´ espaciosytienelongitudL.(1 L<=40,0 R L)
≤ ≤ ≤
Salida
LacadenaSdespue´sderealizarRrotacionesaladerecha.
Ejemplosdeentrada Ejemplosdesalida
SuperNintendoChalmers 8 ChalmersSuperNintendo

106 Cap´ıtulo5 Cadenas
5.9.6.
JV-1246:Contarletras
Escribaunprogramaqueleaunaletrayunafraseycuentecuantasvecesserepitelaletraenlafrase.
Entrada
LaentradaconsistededoslA˜neas.LaprimeralA˜neacontieneelcaracteracontar.LasegundalA˜neacontiene
lafrasetodaenminA˜osculas.
Salida
Enlasalidaescribalacantidaddevecesqueelcaracterapareceenlafrase.
Ejemplosdeentrada Ejemplosdesalida
i 2
universidad mayor de san andres

5.9 Ejercicios 107
5.9.7.
JV-1110:Chewbacca
Queremossabersi”HanSolo”o”Chewbacca”esta´ hablando,¿Co´modistinguimosquie´nesta´ hablando?.
SesabequeChewbaccaso´loconocedosletraslaa´’y’r’.Setedara´ unacadenaydebeimprimirquie´nesta´
hablando, si esta´ hablando Chewbacca imprimir ”Chewbacca” (sin comillas) y si esta´ hablando Han Solo
imprimir”HanSolo”(sincomillas).Soloseproporcionaranletrasminu´sculas.
Entrada
Unacadenadelongitudnomayora100000.
Salida
”HanSolo”siesta´ hablandoHanSoloy”Chewbacca”siesta´ hablandoChewbacca.
Ejemplosdeentrada Ejemplosdesalida
este es el problema facil Han Solo

108 Cap´ıtulo5 Cadenas
5.9.8.
JV-1066:Jakiado
Lejackiaronsucontrasen˜adeFacebookaBotas,ypublicaronenInfoamigosqueesgay.Ahoradebecrear
unanuevacontrasen˜ayestaveznodebesertanobvia.Sedicequeunacontrasen˜aesseguracuandotieneal
menosunaletramayu´scula,unaminu´scula,unnu´meroyuncaracterespecial.Ayudaaverificarsilanueva
contrasen˜adeBotasesseguraono.
Entrada
La entrada comienza con T casos de prueba (1 T 100000). Cada caso de prueba es una contrasen˜a
≤ ≤
conma´ximo20caracteresyquesoloconstademinu´sculas,mayu´sculas,nu´merosyloscaracteresespeciales
arroba,punto,barrabaja,menor,mayoryguio´n.
Salida
Si la contrasen˜a es segura, imprimir ”Dale no te jackiaran esta vez.”sin comillas. Caso contrario imprimir
”NovadarBotas.”.
Ejemplosdeentrada Ejemplosdesalida
5 No va dar Botas.
Botas123 No va dar Botas.
75803727 Dale no te jackiaran esta vez.
B0t45_Rul35 No va dar Botas.
31-07-1996 Dale no te jackiaran esta vez.
D0R4_l4_Expl0r4D0r4_I_<3_U

5.9 Ejercicios 109
5.9.9.
JV-1375:BuscandoelOro
EnesteprogramadebesbuscarlaprimerapalabraOROenunacadena.
Luegoimprimirlaposicio´ndondecomienzaydondeacaba.Porejemploparalacadena:abcdefOrOefgLa
salidasera´:
6 8
Entrada
Laentradaconsistedeunacadenaenletrasmayu´sculasyminu´sculas.
Salida
Imprima en la salida la posicio´n donde esta´ la palabra ORO, puede ser en mayu´sculas o minu´sculas
indistintamente.Sinoexistelapalabraimprima-1
Ejemplosdeentrada Ejemplosdesalida
abcdefOrOefg 6 8

110 Cap´ıtulo5 Cadenas
5.9.10.
JV-1435:Elk-esimod´ıgito
Dadounnu´meroenteroNaveriguarlacantidadded´ıgitosquetieneestenu´mero,yadema´sdeterminarcual
essuk-esimod´ıgito.
PorejemploparaN =18421yk =3,elnu´merotiene5d´ıgitosyeltercerd´ıgitoes4.
Entrada
Laentradaconstadedosnu´merosN(1 N 1 1018),elnu´meroaevaluar,yKeld´ıgitoqueestamos
≤ ≤ ∗
interesadosenconocer,segarantizaqueKsiempresera´ menoroigualalnu´meroded´ıgitosdeN.
Salida
Lasalidaconstadedosnu´merosseparadosporunespacio,lacantidadded´ıgitosdelnu´meroN,yelk-e´simo
d´ıgitodeeste
Ejemplosdeentrada Ejemplosdesalida
18421 3 5 4

5.9 Ejercicios 111
5.9.11.
JV-1436:Elmayorposible
El pequen˜o Lua ten´ıa anotado un nu´mero de la suerte en un papel, con el que podr´ıa ganar la loter´ıa; sin
embargo Mija el envidioso quer´ıa ganar la loter´ıa as´ı que comenzaron a pelear jalando el papel y este se
partio´ en 3 (y Mija el envidioso se fue corriendo, temiendo ser golpeado por lo que hizo); al recoger las
3 partes Lua noto´ que no sab´ıa cual era el nu´mero original; pero el sabe que de todas las opciones que se
puedenformarjuntandolos3trozosdepapelelnu´meroma´sgrandeposible,eselnu´merodelasuerte...El
u´nicoproblemaesqueelnosabecontartodav´ıaas´ıquetepideayudaparareconstruirelnu´merooriginal.
Porejemplosupongamosquelos3trozosdepapelmarcan123,817,1001
Elmayornu´meroquepuedesformarjuntandoestos3trozoses8171231001.
AyudaaLuaarearmarelnu´merodelasuerte
Entrada
Setedara´3nu´merosenterosa,b,ccuyasumaded´ıgitosesmenoroiguala15d´ıgitos,ysonsiempremayores
oigualesa0.
Salida
Imprimirelnu´merodelasuertedeLua
Ejemplosdeentrada Ejemplosdesalida
123 817 1001 8171231001

112 Cap´ıtulo5 Cadenas
5.9.12.
JV-1348:Esperanto
Los nu´meros son mucho ma´s fa´ciles de escribir en esperanto que en espan˜ol. Los nu´meros del 1 al 10 se
detallancomosigue:unu,du,tri,kvar,Kvin,ses,Sep,OK,Nau,dek.Nu´merosdel11al19seescriben:
dek unu,dek du,...,dek Nau,undekseguidodeunsoloespacioyelnombredelu´ltimod´ıgito.Nu´meros
20al29seescriben:dudek,dudek unu,dudek du,...,dudek Nau.Delmismomodo,30estridek,...,90
esNaudek.So´loseunenelnu´merodedecenaydek.Nohayexcepcionescomodoceoquinceenespan˜ol.
Entrada
Laentradaconsisteenvarioscasosdeprueba.Cadacasodepruebaesunnu´meroenteron,1 n 99en
≤ ≤
unal´ınea.Laentradaterminacuandonohayma´sdatosenlaentrada.
Salida
Porcadacasodepruebaenlaentradaescribaunal´ıneaconelnombreenesperanto.
Ejemplosdeentrada Ejemplosdesalida
1 unu
90 Naudek
11 dek unu
77 Sepdek Sep

5.9 Ejercicios 113
5.9.13.
TapicesdeColores
ATarolegustanlascosasdecolores,especialmentelostapices.
ElcuartodeTaroesta´ divididoenLtapicescuadradosorganizadosenunal´ınea.Cadatapizesdeunodelos
siguientescolores:rojo,verde,azuloamarillorepresentadosporR,G,B yY respectivamente.Austedle
danuncadenarepresentandolostapicesdelcuarto.Elcara´cteridelcuartorepresentaelcolordeltapiz.
Hadecididocambiarelcolordealgunostapicesdetalformaquedostapicesadyacentesnotenganelmismo
color.
Lepidenhallarelm´ınimonu´merodetapicesquehayquecambiar.
Porejemplo:
SilaentradafueraRRRRRRcambiamosaRGRGRGylarespuestaescambiar3.
SilaentradafueraBBBYYYYYY larespuestaes4,porquepodemoscambiaraBRBYRYRYR.
Entrada
Laprimeral´ıneaindicacuantoscasosdepruebahay.Lassiguientesl´ıneastienenuncasodepruebaporl´ınea.
Cadal´ıneaesunacadenaconunma´ximode10caracteresrepresentandoloscoloresdelostapices.
Salida
Lasalidaeselnu´merodetapicesquehayquecambiar.Seimprimeporcadacasodepruebaunnu´meroen
unal´ınea.
Ejemplosdeentrada Ejemplosdesalida
5 3
RRRRRR 3
GGGGGGG 4
BBBYYYYYY 0
BRYGYBGRYR 3
RGGBBBRYYB

114 Cap´ıtulo5 Cadenas
5.9.14.
JV-1363:Flechama´sLarga
En este problema una flecha a la izquierda se define como el cara´cter < seguido inmediatamente de cero
o ma´s caracteres . Un flecha doble a la izquierda se define como un cara´cter < seguido de cero o ma´s
−
caracteresconsecutivos=.
Unaflechaaladerechasedefinecomocerooma´scaracteres seguidosdelcara´cter>.Unflechadoblea
−
laderechasedefinecomocerooma´scaracteres=seguidosdelcara´cter>.
Dadaunacadenasequierehallarlalongituddelaflechama´slarga.
Entrada
La entrada contiene varios casos de prueba. Cada caso de prueba es una cadena en una l´ınea. La cadena
contieneentre1y50caracteres.Cadacara´ctersera´ <,>, ,=.
−
Laentradaterminacuandonohayma´sdatos.
Salida
Por cada caso de prueba escriba en una l´ınea la longitud de la cadena ma´s larga. Si no existe una cadena
escriba 1.
−
Ejemplosdeentrada Ejemplosdesalida
<--->--==> 4
<<<<<<<<<< 1
----==- -1
<----=====> 6

5.9 Ejercicios 115
5.9.15.
JV-1364:Fa´cilSQL
SQL(StructuredQueryLanguage,LenguajeEstructuradodeConsulta)esunlenguajehechoparamanipular
los datos contenidos dentro de una Base de Datos. Cada tabla en una Base de Datos tiene un DDL (Data
DefinitionLanguage,LenguajedeDefinicio´ndeDatos)yunDML(DataManagementLanguage,Lenguaje
deManipulacio´ndeDatos).
ParahacerlaManipulacio´ndeDatosma´sfa´cil,queremoscrearlasentenciaSELECT,usandolaDefinicio´n
deDatosdecadatabla,queusalasentenciaCREATE TABLE.
Porejemplo,tenemoslatabla:CREATE TABLE table1 (field1 type1, field2 type2)Yparaobtener
sucontenidousamos:SELECT field1, field2FROM table1
TutareaesdadaunasentenciaCREATETABLE,construirlasentenciaSELECT.
Entrada
Laentradatienevarioscasosdeprueba.Cadal´ıneacontieneunasentenciaCREATE TABLE.Elfinde
laentradaesrepresentadaporun#.
Salida
ParacadasentenciaCREATE TABLE,imprimirlasentenciaSELECT
Ejemplos de entrada
CREATE TABLE table1 (field1 type1, field2 type2)
CREATE TABLE table2 (field3 type3, field4 type4, field5 type5, field6 type6)
#
Ejemplos de salida
SELECT field1, field2 FROM table1
SELECT field3, field4, field5, field6 FROM table2

116 Cap´ıtulo5 Cadenas
5.9.16.
JV-1445:Quitarpuntuacio´n
A algunos escritores les gusta super enfatizar ciertos puntos utilizando mu´ltiples exclamaciones en lugar
de una. Por ejemplo que Ba´rbaro!!!!!. Otras veces expresan su sorpresa con mu´ltiples exclamaciones e
interrogaciones,porejemploRealmentetegusta!?!?!?!?.
Usted esta´ editando un documento para su publicacio´n, y quiere eliminar la puntuacio´n extra. Cuando ve
variossignosdeexclamacio´nseguidoslosremplazaporunosolo.Siveunconjuntodeinterrogacionescon
unooningunaexclamacio´nremplazarlosporunainterrogacio´nsimple.Siveexclamacioneseinterrogaciones
combinadasremplazarporunainterrogacio´n.Vealosdatosdeentradaysalidaparamayoresejemplos
Entrada
Laentradaconsistedevarioscasosdeprueba.Cadacasodepruebavieneenunal´ıneaconteniendoeltexto
a procesar. Tendra´ entre 1 y 50 caracteres inclusive, letras mayu´sculas, minu´sculas, espacio y signos de
puntuacio´n,exclamacio´neinterrogacio´n.
Laentradaterminacuandonohayma´sdatos.
Salida
Porcadal´ıneadeentradaimprimalacadenamodificadadeacuerdoalaexplicacio´n.
Ejemplos de entrada
"Este queso esta muy bueno!!!!!"
"De verdad le gusta el queso!?!?!?!!!?"
" !!?X! ?? Es delicioso!!! ??!a!?!"
Ejemplos de salida
"Este queso esta muy bueno!"
"De verdad le gusta el queso?"
" ?X! ? Es delicioso! ?a?"

5.9 Ejercicios 117
5.9.17.
JV-1446:EspejodelReloj
Ustedesta´ sentadofrenteaunespejoymiralaimagendeunrelojsituadodetra´sdeusted.Quieresaberque´
horaes.Elrelojesunrelojtradicional,quemarca12horas(sinnu´merosescritos).Tieneunminuteroyuna
agujaquemarcalashoras(lamanecilladelashorasesma´scorta,demodoqueustedpuededistinguirla).
Dadaunacadenaqueindicaeltiempocomoseveenelespejo.selepidedevolverunacadenaconlahora
real.
Por ejemplo si nos dan la cadena 10 : 00 como vemos en la imagen la respuesta sera´ 02 : 00.
Entrada
La entrada consiste de varios casos de prueba. Cada caso de prueba es una cadena que viene en una l´ınea.
Indica la hora en el formato HH : MM, donde HH es la hora y tiene dos d´ıgitos, y MM es el minuto
tambie´n con dos d´ıgitos. La hora esta´ entre 00 y 11, inclusive, donde 00 representa el 12 de la tarde. Los
minutossonunnu´meroentre00y59,inclusive.Laentradaterminacuandonohayma´sdatos.
Salida
Porcadacasodeprueba,devuelveunacadenaenelmismoformatoqueconeltiemporeal.
Ejemplosdeentrada Ejemplosdesalida
10:00 02:00
01:15 10:45
03:40 08:20
00:00 00:00

6
Aritm´etica B´asica
6.1.
Introduccio´n
Sehacemuyimportanterevisarlateor´ıadenu´merosenelaprendizajedelaprogramacio´n.Esteconocimiento
permite comprender los aspectos que hacen al proceso computacional, tales como las capacidades de la
ma´quina,eltaman˜oma´ximodenu´merosquesepuedentratarycomotrabajarconnu´merosma´sgrandes.
Au´n cuando esta es una presentacio´n elemental en el tratamiento de este cap´ıtulo se toman en cuenta los
aspectosrelativosaltiempodeprocesoparahacereficientelosalgoritmosexpuestos.
Recordemosdelcap´ıtulo2quelenguajedeprogramacio´nJavatienevariostiposdevariablesenterasquese
muestranenelcuadro6.1.
tipo Nro.Bytes Nro.Bits Rangodenu´merospermitido
byte 1bytes 8bits desde (27+1)hasta +27
−
short 2bytes 16bits desde (215+1)hasta +215
−
int 4bytes 32bits desde (231+1)hasta +231
−
long 8bytes 64bits desde (263+1)hasta +263
−
Cuadro 6.1 TiposdevariablesenterasenJava
Sehacemuynecesarioconocercomoeseltiempodeprocesodelasoperacionesaritme´ticasdecadaunade
ellasconlafinalidaddeescogerlasma´sapropiadaspararesolverunproblema:
ELtiempodeprocesodelasoperacionesaritme´ticasenlasvariablesde64bitsdemorancasieldoble
delasde32bits.
Lasoperacionesdedivisio´ndemoranma´sdeldobledelasoperacionesdemultiplicacio´n
Lasoperacionesdemultiplicacio´ndemorancasieldobledelasoperacionesdesumayresta.
lasoperacionesdesumayrestademoranigual.
6.2.
Sistema de numeraci´on
Unsistemadenumeracio´neselconjuntodes´ımbolosquepermitenconstruirtodoslosnu´merosva´lidos.En
elsistemadecimalutilizamosloss´ımbolos0,1,2,3,4,5,6,7,8,9.
Enfuncio´ndelacantidaddes´ımbolospodemosclasificarlossistemasdenumeracio´ncomosigue:
Binariodenominanlosquetienensolocondoss´ımbolos.
Octaleslosquetienen8s´ımbolos.
Decimalelsistemaqueutilizamosyquetiene10s´ımbolos
Hexadecimallosquetienen16s´ımbolos.
Vigesimalsitiene20s´ımbolos.
119

120 Cap´ıtulo6 Aritme´ticaBa´sica
Generalmentelasbasesdenumeracio´nlasrepresentamosconnu´merosdel0al9.Cuandonosonsuficientes
agregamos las letras del alfabeto. Por ejemplo en la base hexadecimal agregamos las letras a,b,c,d,e,f a
los10d´ıgitosnume´ricos.Deestaformapodemosrepresentarnu´meroshastalabase36,quecorrespondea
las26letrasdelalfabetoma´slos10nu´meros.Estonoesunalimitacio´n,sepuederepresentarunnu´meroen
cualquierbaseBsiemprequesepuedanescribirBs´ımbolosdiferentes.Porejemplosiqueremosescribirun
nu´meroenbase2000,podemosutilizarcomos´ımbolosel0,1,.....,1998,1999.
6.2.1.
Teoremafundamentaldelanumeracio´n
Teorema 1. Sea N un nu´mero valido en la base de numeracio´n b que tiene k d´ıgitos d el nu´mero N se
i
puedeconstruircomosigue:
k−1
N = bid
i
i=0
X
Porejemploenlabasedenumeracio´ndecimalelnu´mero123seescribecomo:
k=2
10id =1x102+2x101+3x100
i
i=0
X
Enbasebinariaelnu´mero1010seescribecomo:
1x23+0x22+1x21+0x20
Multiplicar un nu´mero por la base es equivalente a agregar un cero a la derecha del nu´mero. Utilizando el
ejemploanterior:1x23 = 1000,elsiguientete´rminoes1x21 = 10sumandoambosvolvemosaobtenerel
nu´merooriginal1010.
Comoejemplodenumeracio´nveamoslanumeracio´nenbase2ybase3.
Numeracio´nBinaria
0 0
1 1
2 10
3 11
4 100
Numeracio´nTernaria
0 0
1 1
2 2
3 10
4 11

6.2 Sistemadenumeracio´n 121
6.2.2.
Composicio´nydescomposicio´ndenu´meros
6.2.2.1. Descomposicio´n
Denominamosdescomposicio´ndenu´meroasepararelmismoensusd´ıgitoysellamacomposicio´navolver
aconstruirelnu´meroapartirdesusd´ıgitos.
Paradescomponerunnu´meroebbaseB ensusd´ıgitos,seutilizaelteorema1,aldividirunnu´meroporla
basesequitaelu´ltimod´ıgito,porlotantoelrestodeladivisio´nnosproporcionaraeste.Veamosunejemplos.
Siqueremosdescomponerelnu´mero5263ensusd´ıgitosprimerosehallaelrestodespue´sdedividirpor10
tendremos el nu´mero 3. Segundo se divide el nu´mero por 10 para obtener 526. El proceso se repite hasta
obtenertodoslosd´ıgitos.
Elprogramasiguientetomaunnu´merodecimal,labaseeimprimelosd´ıgitosdeesenu´mero.
public class Descompone
{
public static void main(String [] args)
{
int n=9876, b=10,d;
while (n>0)
{
d=n%b;
n/=b;
System. out . print (d+” ”);
}
}
}
Elresultadodelaejecucio´ndeesteprogramaes:
6789
Comosemuestralosd´ıgitosseobtienendelmenossignificativoalma´ssignificativo.
6.2.2.2. Composicio´n
Denominamos composicio´n a formar el nu´mero a partir de sus d´ıgitos. Esto coincide exactamente con el
teorema1.Parasimplificarelprocesodeprogramacio´ncambiaremosunpocolafo´rmulapresentada.
k−1
N = bid
i
=d k−1bk−1+d k−2bk−2...+d
0
i=0
X
Factorizandobobtenemos:
b(d
k−1bk−2+d k−2bk−2...+d
1)+d
0
Volvemosafactorizarb
b(b(d
k−1bk−3+d k−2bk−4...d
2)+d 1)+d
0
Haciendoestorepetidamentetenemos:
b(b(b......(bd k−1)+d k−2)......+d 2)+d 1)+d
0

122 Cap´ıtulo6 Aritme´ticaBa´sica
A fin de implementar en un programa primero observamos que es conveniente comenzar del d´ıgito ma´s
significativo. Para incluir un segundo nu´mero multiplicamos por la base el resultado anterior y luego
sumamos el siguiente d´ıgito. Si tenemos los d´ıgitos del nu´mero 8764 se puede conformar como sigue:
(10(10(8 10+7)+6)+4).
∗
Elsiguienteprogramadescomponeycomponeelnu´mero8764enbase10;
public class Compone
{
public static void main(String [] args)
{
int n=9764, b=10,d;
int c=0; // componer el numero
System. out . println (”Digitos del nA˜omero”);
while (n>0)
{
d=n%b; // descomponer
n/=b;
System. out . print (d); // componer
c=c 10+d;
∗
}
System. out . println ();
System. out . println (”Numero que se recompuso”);
System. out . println (c);
}
}
Si,ustedcodificaelprogramadecomposicio´npodra´apreciarquelacomposicio´ncreaelnu´meroenelorden
enqueaparecenlosd´ıgitos,yenesteejemploelnu´meroquedoinvertido.
6.2.3.
Cambiodebase
Elcambiodebasesentresistemasdenumeracio´nsehacemuyfa´cilutilizandoelteorema1yrealizandolas
operacionesaritme´ticasenbasedecimal.Veamosunejemplo,siqueremosconvertirelnu´mero3221enbase
4adecimaltenemos:
3x43+2x42+2x41+1=233
Ahora para convertir el nu´mero 233 de base 4 hacemos el proceso inverso, primero hallamos el mo´dulo 4
paraobtenerelu´ltimod´ıgitoluegodividimoselnu´meroporlabaseobteniendolasiguientetabla:
Nu´mero Mo´dulo
233 1
58 2
14 2
3 3
Recuperando los valores del ultimo al primero obtenemos el valor en base 4. De igual forma se procede
con cualquier base de numeracio´n, sin embargo existen algunos algoritmos para casos especiales que se
utilizanconmuchafrecuencia,talescomolosnu´merosbinarios,octales,yhexadecimalescomosemuestra
acontinuacio´n.

6.2 Sistemadenumeracio´n 123
Nu´merosbinarios
Los nu´meros binarios son la forma ba´sica en la que esta´n representados los nu´meros en la computadora. y
consistendeunosyceros.Paradesplegarenpantallaunnu´merohayqueconvertireste,primeroadecimaly
esalgoqueelcompiladorhaceautoma´ticamente.Paraobtenersurepresentacio´nbinariaessuficientemostrar
losbitsindividualesdeunavariable.
Pararealizaroperacionesconnu´merosbinariosseutilizanlasoperacionesdebits:and(&),or()yxor( ).
|
Utilizarestasoperacionesenlugardelasoperacionesaritme´ticashaceelprocesoma´sra´pido.Porejemplosi
V
unnu´meroespotenciadedos,esparosiunbittieneunvalorespecifico.
Nu´merosOctales
Siendoques3 = 8paraconvertirdebinarioabaseoctalessuficienteconagruparlosbitsengruposdetres
comenzandodesdeladerechaymostrarsus´ımboloequivalente.Porejemplo:
1 0 0 1 1 0 1 1 0 0
correspondea1154
1 1 5 4
Nu´merosHexadecimales
Deformasimilarcomo16=24agrupamoslosnu´merosde4encuatro.
1 0 0 1 1 0 1 1 0 0
quecorrespondea:
2 6 13
Enlarepresentacio´nhexadecimallosnu´meros10,11,12,13,14,15serepresentanconlasletrasA,B,C,D,E,F
respectivamente. Por este motivo el equivalente hexadecimal quedara representado por 16D. Este tipo re-
presentacio´n hoy es muy utilizado en las computadoras y solo por citar un ejemplo, las tarjetas de red se
identificanporsunu´meroMAC,queserepresenta12d´ıgitoshexadecimales.
6.2.4.
Logaritmos
Definicio´n
ab =csignificaquelog c=bdondeasedenominalabasedeloslogaritmos.
a
Paraobtenerelnu´meroded´ıgitosdeunnu´meroN enbaseblafo´rmula log N +1.Porejemplocuantos
⌊ b ⌋
d´ıgitosserequierenpararepresentarelnu´mero123456aplicandolafo´rmulatenemos: log 123456 +1=
⌊ 10 ⌋
6.
Se procede de forma similar en cualquier base, por ejemplo el nu´mero 10 en binario requiere 4 d´ıgitos,
log 10=3,3+1=4.Elnu´merodecimalenbinarioesel1010.
2
Algunaspropiedadesdeloslogaritmosseacontinuacio´n:

124 Cap´ıtulo6 Aritme´ticaBa´sica
1. log(ab)=log(a)+log(b)
2. log(a/b)=log(a) log(b)
−
3. log(ab)=blog(a)
4. log (x)=log (x)/log (b)
b a a
5. alogb =bloga
Para entender el concepto de logaritmo, podemos hallar cuantas veces podemos dividir un nu´mero por la
base del logaritmo. Por ejemplo log 16 es equivalente a dividir 16 por dos 4 veces en este caso tenemos
2
16/2,8/2,4/2,2/2cuandollegamosa1terminamoslasdivisionesyvemosqueson4,porloquelog 16=4
2
6.3.
Series Simples
Supongamosqueu(n)esunafuncio´ndefinidaparanvalores.Sisumamose´stosvaloresobtenemos:
s(n)=u(1)+u(2)+u(3)........+u(n).
Esmuycomu´nelcambiarlanotacio´nalasiguienteforma
s =u +u +u ........+u .
n 1 2 3 n
osimplemente
n
s = u .
n i
i=1
X
6.3.1.
Seriearitme´tica
Unaseriearitme´ticapuedeexpresarsecomounasecuenciaenlaqueexisteunadiferenciaconstante,llamada
razo´n,entredoselementoscontiguos.Lanotacio´nmatema´ticaparadescribirlaescomosigue:
s =a,a+d,a+2d,........,a+(n 1)d.
n
−
Lasumadelosprimerosnte´rminosdeunaseriearitme´ticapuedeexpresarsecomo
n
n(a +a ) d
s = a = 1 n =(an+n(n 1))
n i
2 − 2
i=1
X
dondedeslarazo´no´ sealadiferenciaentredoste´rminos.
6.3.2.
Seriegeome´trica
Unaseriegeome´tricaesunasecuenciadete´rminosdondeloste´rminostienelaforma
a,ar,ar2,ar3....,arn
lasumadee´staseriepodemosexpresarlacomosigue:
n a(1 rn)
s = ari = −
n
(1 r)
i=0 −
X

6.4 SecuenciasImportantes 125
engenerallasumadeunaseriegeome´tricasedenominaconvergentecuandotiendeaunl´ımite,yestoseda
siysolosirn tambie´ntiendeaunl´ımite.Deestopodemosdecirqueunaseriegeome´tricaesconvergentes´ı
ysolos´ı 1<r <1.
−
6.3.3.
Propiedadesdelasumatorias
Propiedaddistributiva
n n
ci=c i (6.3.1)
i=1 i=1
X X
Propieadadasociativa
n n n
(a +b )= a + b (6.3.2)
i i i i
i=1 i=1 i=1
X X X
Propiedadconmutativa
a = a (i) (6.3.3)
i p
i X∈K p(Xi)∈K
6.3.4.
Seriesimportantes
n
s = 1=n (6.3.4)
n
i=1
X
n
s = i=n(n+1)/2 (6.3.5)
n
i=1
X
n
s = i2 =n(n+1)(2n+1)/6 (6.3.6)
n
i=1
X
n
s = ir =nr+1/r+1+p (n) (6.3.7)
n r
i=1
X
donderesunenteropositivoyp (n)esunpolinomiodegrador.
r
n
1
H = (6.3.8)
n
i
i=1
X
e´staseriesedenominaseriearmo´nicaylog(n+1)<H 1+logn.
n
≤
6.4.
Secuencias Importantes
Cuandosehabladeunasecuencia,unoserefiereaunalistadenu´merosote´rminos.Porejemplolosnu´meros
mu´ltiplosde2queson2,4,6,8,10,....Loimportanteesqueelordendebeserlo´gico.Encambiocuando
nosreferimosaunaseriees necesario hallarlasumadeloste´rminos,por ejemplo lasumadelosnu´meros
pares.
Existe una enciclopedia en l´ınea donde se pueden revisar mu´ltiples secuencias, e´sta disponible en
https://oeis.org/.Presentamosalgunassecuenciasimportantesquetienenmu´ltiplesaplicaciones.

126 Cap´ıtulo6 Aritme´ticaBa´sica
6.4.1.
Nu´merosTriangulares
Cadanu´merotriangularsedefinecomosigue:
n(n 1)
T = −
n
2
Estosnu´merosseformandelaseriearitme´ticacomenzandodesde1yconrazo´nde1.Losprimerosnu´meros
nu´merosson:
n T
n
1 1
2 3
3 6
4 10
5 15
6 21
Teorema2. LasumaT n+T n−1esuncuadradoperfecto.
Demostracio´n. Lademostracio´nsepuederealizarsumandolasexpresionesdeestosdosnu´meros:
(n+1)n (n 1+1)(n 1) 1
+ − − = (n2+n+n2 1)=n2
2 2 2 −
Lasumadelosnu´merosdelosprimerosnnu´merostriangularesseobtieneconlasiguienteformula:
n(n+1)(n+2)
6
6.4.2.
Nu´meroscuadradosocuadradosperfectos
Sedenominancuadradosperfectosonu´meroscuadradosaaquellosnu´meroscuyara´ızcuadradaesunnu´mero
natural.Losprimerosnu´merosson:1,4,9,16,25...quesignificaT =n2.
n
Unapropiedadinteresantedeestosnu´merosesque:
n
2i 1=n2
−
i=1
X
Veamosunejemplo,sean=4:
4
2i 1=1+3+5+7=16=42
−
i=1
X

6.5 Divisibilidad 127
6.4.3.
Nu´merosdeFibonacci
La sucesio´n de nu´meros de Fibonacci es aquella que se forma por la fo´rmula T n = T n−1 + T n−2. Los
primeros dos nu´meros se definen como T = 0,T = 1. Esta serie produce la siguiente secuencia de
0 1
nu´meros. 0,1,2,3,5,8,13,21.... En este cap´ıtulo solo se menciona pero se propone un cap´ıtulo dedicado
alamisma.
6.4.4.
Nu´merosPrimos
Sellamannu´merosprimosaquellosnu´meroscuyou´nicosdivisoressonel1yelmismonu´mero.Lasecuencia
delosprimerosnu´merosprimoses:
2,3,5,7,11,13,17,23...
Estasecuencianotieneunacaracter´ısticaquedescribalageneracio´n,porloquesehacemuyinteresantesu
estudio,porloqueenellibrohaytodouncap´ıtulodedicadoasuestudio.
Hay que hacer notar que el nu´mero 1 no se considera nu´mero primo, porque el teorema fundamental de
la aritme´tica indica que todo nu´mero tiene una u´nica descomposicio´n en nu´meros (factores) primos. Por
ejemplo el nu´mero 12 tiene una u´nica descomposicio´n que es 22 3. Si se incluye el 1 se puede escribir
∗
1 22 3conloquesetiene2representaciones.
∗ ∗
6.5.
Divisibilidad
Enlateor´ıadenu´meroslanotacio´nabseleeadividebsignificaqueb=kaparaalgu´nk >0.Tambie´nse
|
dicequebesmu´ltiplodea.
Siabdecimosqueaesundivisordebporejemplolosdivisoresde20son:1,2,4,5,10y20.
|
Todoenteroa,esdivisibleporeldivisortrivial1.Losdivisoresnotrivialessedenominanfactores.
Cuandounnu´merotienecomou´nicodivisorelnu´mero1yasimismosedenominanu´meroprimo.
Teorema 3. Para cualquier entero a y un nu´mero positivo n existen enteros k y r tal que 0 r < n y
≤
a=qn+r
Elvalorq = a/n sedenominacocientedeladivisio´nyrdedenominaresiduooresto.Elvalorrtambie´n
⌊ ⌋
seexpresacomor =a m´od n.Deestovemosquenasiysolosia m´od n=0
|
Sidbydaentoncesdesuncomu´ndivisordeayb.Enestecaso,severifica
| |
d(a+b)
|
yenuncasoma´sgenerald(xa+yb)
|
sibayabsignificaquea= b
| | ±
sibasignificaqueb aoquea=0
| ≤
6.6.
Aritm´etica modular
Laaritme´ticamodularesunadelasaplicacionesma´simportantesdelateor´ıadenu´meros.Esta´representada
porlafuncio´n m´od .Lafuncio´nmo´dulorepresentaelrestodeladivisio´n.Porejemploa m´od bsignifica

128 Cap´ıtulo6 Aritme´ticaBa´sica
quequeremoshallarelrestodea/bquerepresentamosmatema´ticamentecomo:
a
a m´od b=a b (6.6.1)
− b
j k
Laaritme´ticamodulartambie´ndefineunsistemadenumeracio´n.Veamosporejemplolasecuencia:
0 m´od 3,1 m´od 3,2 m´od 3,3 m´od 3,4 m´od 3....
evaluandotenemos0,2,1,0,1...queequivalealanumeracio´nenbase3.
Propiedades
Presentamosalgunaspropiedadesimportantesdelaaritme´ticamodular.
Suma (x+y) m´od m=(x m´od m+y m´od m) m´od m.
Porejemplo:
(8+7) m´od 3=15 m´od 3=0
yporlapropiedaddelasuma
(8 m´od 3+7 m´od 3) m´od 3=(2+1) m´od 3=0
Resta La resta es solo la suma con valores negativos por los que (x y) m´od m = (x m´od m y
− −
m´od m) m´od m.
Multiplicacio´n La multiplicacio´n xy m´od m = (x m´od m)(y m´od m) m´od m. Esto se da debido a
quelamultiplacio´nessimplementeunasumarepetida.
Divisio´n Noexisteelinversodelamultiplicacio´ncomolaconocemosporejemploveamos:dx m´od m =
dy m´od msepuedepensarquepodemossimplificardobteniendox m´od m=y m´od m,quenose
cumpleentodosloscasos.Veamosunejemplo:
6 2 m´od 3=6 1 m´od 3=0
· ·
sisimplificamosel6tenemos
2 m´od 3=1
queesdiferentedecero.
Soloesposiblerealizarestassimplificacionescuandoelu´nicodivisorcomu´nentre(d,m)esel1.
Existen muchas aplicaciones de la aritme´tica modular, por ejemplo en el calendario los d´ıas de la semana
correpondenaunaaritme´ticamo´dulo7,lashoras,minutosysegundoscorrespondenalmo´dulo60.Hallarel
u´ltimod´ıgitodeunnu´merodecimalcorrespondeaunaaritme´ticamo´dulo10.
El ejemplo que se presenta es extractado de [Miguel A. Revilla 2003]. Hallar el u´ltimo d´ıgito del nu´mero
2100.Parae´stonoesnecesariohallarelvalordelexponenteyluegoobtenerelu´ltimod´ıgitosepuederesolver
comosigue:

6.7 Exponenciacio´nRa´pida 129
23 m´od 10=8
26 m´od 10=(8 8) m´od 10=4
·
212 m´od 10=(4 4) m´od 10=6
·
224 m´od 10=(6 6) m´od 10=6
·
248 m´od 10=(6 6) m´od 10=6
·
296 m´od 10=(6 6) m´od 10=6
·
2100 m´od 10=296 23 21 m´od 10=6 8 2 m´od 10=6
· · · ·
6.7.
Exponenciaci´on R´apida
Cuandoqueremoshallarablaprimeraideaquesetieneeseldemultiplicaratodaslasvecesnecesariasdadas
porelexponenteb.Observandoalgunaspropiedadesdelosexponentesesposiblerealizarestaoperacio´nen
formamuchoma´seficiente.Tomandoencuentalapropiedad:
ab =a2b a2b =(a2b )2
quesecumplecuandobespar,podemosreescribirlapotenciacomosigue:
1. Cuandobesparhaga(a2b)2luegob=b/2
2. Cuandobesimparhagaaa(2b)2luegob=b/2
Supongamosquequeremoshallarp=27lospasosaseguirson;
a b p
2 7 1
4 3 2
16 1 8
256 0 128
Elprogramaqueimplementaestoes:
public class Potencia
{
public static void main(String [] args)
{
int a=2,b=7,p=1;
while (b>0)
{
if ((b&1)==1) // Verificar si es par
{
p =a;
∗
}
b=b>>1; // dividir por 2
a =a;
∗
}
System. out . println (p);
}
}

130 Cap´ıtulo6 Aritme´ticaBa´sica
6.8.
M´aximo comu´n divisor
Elma´ximocomu´ndivisordedosnu´merosa,bambosdiferentesacero,sedenominaaldivisorcomu´nma´s
grandedea,b.Selodenominacomomcd(a,b).Sedefinemcd(0,0)=0.
Como ejemplo, tomemos los nu´meros 20 y 8. Los divisores del nu´mero 20 son: 20,10, 5,4 y 2. Los
divisores del nu´mero 8 son el 8, 4 y 2. De aqu´ı vemos que el ma´ximo comu´n divisor es el nu´mero 4. Para
resolver adecuadamente este problema se construye un programa, inicialmente con la idea explicada, para
posteriormentebuscarunsolucio´nma´seficiente.
Pararealizarunaprimeraaproximacio´nalasolucio´ndelproblemaprobaremostodoslosnu´meroshallando
elma´ximonu´meroquedividaaambos.
Mcd( int a, int b)
{
int mcd()
{
int i ;
for (i=b; i>1;i )
−− {
if (((a%i==0) && (b%i==0)))
{
break;
}
}
return (i );
}
}
Ana´lisis:
Se puede apreciar que primero a > b cuando hallamos el primer divisor este ya es ma´ximo porque
comenzamos en b y vamos restando de uno en uno. En el peor caso cuando el ma´ximo comu´n divisor es
1 el algoritmo realiza el ma´ximo nu´mero de operaciones, que son b divisiones en el peor caso, que se da
cuandonotienenningu´ndivisorencomu´n.
Paramejorarestealgoritmosehacenecesarioanalizaralgunaspropiedadesmatema´ticas.
mcd(a,b)=mcd( a,b)
−
mcd(a,b)=mcd(a , b)
| | | |
mcd(a,ka)=a
mcd(a,0)= a
| |
mcd(a,a n+b)=mcd(a,b)
∗
Propiedadasociativa.-mcd(a,b,c)=mcd(a,mcd(b,c))
Propiedaddistributiva.-mcd(na,nb)=nmcd(a,b)
Propiedadidempotente.-mcd(a,a)=a)
Propiedadconmutativa.-mcd(a,b)=mcd(b,a)
Teorema 4. Si a,b son nu´meros enteros, diferentes de cero el mcd(a,b) es el elemento ma´s pequen˜o del
conjunto ax+by dondex,y Z.
{ } ∈

6.8 Ma´ximocomu´ndivisor 131
Demostracio´n. Seaq = a/s yseaselenteroma´spequen˜odelacombinacio´nlinealdeayb.Entonces
⌊ ⌋
a m´od s =a qs
−
=a q(ax+by)
−
=a(1 qx)+b(qy)
−
Esto muestra que a m´od s es una combinacio´n lineal de a y b. El nu´mero ma´s pequen˜o que puede dar a
m´od s es 0dado que a m´od s < s.Podemos hacer un ana´lisis similaryencontrar lo mismopara b.Esto
indicaquesayquesbporloquesesundivisorcomu´ndeayb.
| |
De aca´ vemos que mcd(a,b) s. Dado que el mcd(a,b) > 0 y que s divide a ambos a y b debe dividir
≥
tambie´n a una combinacio´n lineal de a y b por lo que mcd(a,b) s. Si mcd(a,b) s y mcd(a,b)
≤ ≥ ≤
entoncesmcd(a,b)=s
Deesteteoremapodemosdeducirlassiguientespropiedades:
Dadoslosnu´merosenterospositivosa,b,n
sinabymcd(a,n)=1entoncesbn.
| |
mcd(na,nb)=nmcd(a,b)(propiedaddistributiva).
Sidaydbentoncesmcd(a,b)d.
| | |
Teorema5. (TeoremadeEuclides)Paracualesquieradosenterosnonegativosa,b
mcd(a,b)=mcd(a,mcd(a m´od b))
Demostracio´n. Sepuedeescribiracomotb+ryreemplazandosetiene
mcd(a,b)=mcd(tb+r,b)
cualquier divisor comu´n de b y a debe dividir tb+r. Cualquier divisor de tb tambie´n es divisor de b que
implicaquecualquierdivisordebdebedividirar.
ElalgoritmodenominadodeEuclidesparahallarelma´ximocomu´ndivisordedosnu´merosesma´seficiente
porque en cada iteracio´n se reduce la cantidad de iteraciones en funcio´n de b. Una implementacio´n del
algoritmoeslasiguiente:
public class Euclides
{
int a, b;
Euclides( int a, int b)
{
int r = b;
while (b > 0)
{
r = a %b;
a = b;
b = r;
}
return (a);
}

132 Cap´ıtulo6 Aritme´ticaBa´sica
}
ElalgoritmodeEuclidesesgeneralmenteunalgoritmosuficientementeeficienteparalamayor´ıadeloscasos,
sinembargosepuedeutilizarunaversionmejoradaquesedenominama´ximocomu´ndivisorbinarioquese
construyecomosigue:
mcd(0,v)=v,porquetododivideacero,yveselnu´meroma´sgrandequedividev.
mcd(u,0)=u.
Siuyvsonpares,entoncesmcd(u,v)=2 mcd(u/2,v/2),porque2esundivisorcomu´n.
∗
Siuesparyvesimpar,entoncesmcd(u,v)=mcd(u/2,v),porque2noesundivisorcomu´n.
Siuesimparyvespar,entoncesmcd(u,v)=mcd(u,v/2).
Siuyvsonambosimpares,yu v,entoncesmcd(u,v)=mcd((u v)/2,v).
≥ −
Siambossonimparesyu<v,entoncesmcd(u,v)=mcd((v u)/2,u).
−
Todosestospasosserepitenhastahallarelmcd.Estealgoritmosedenominabinarioporquelasoperaciones
dedivisio´npordossepuedenhacerconundesplazamientodebitsaladerecha.
6.9.
M´ınimo comu´n mu´ltiplo
Elm´ınimo comu´n mu´ltiplo(mcm) de dos nu´meros es elnu´mero ma´s pequen˜o que es divisiblepor ambos
nu´meros. Por ejemplo el m´ınimo comu´n mu´ltiplo entre 9 y 6 es 18. Para el ca´lculo del m´ınimo comu´n
mu´ltiplonoexisteunalgoritmosimilaraldeEuclidesquefacilitehallarestenu´mero.Estenu´meroseexpresa
comosigue:
mcm(a,b)=min k,k >0y ak y bk
{ | | }
sinembargoesposibleprobarque
mcd(a,b)mcm(a,b)=ab
Enelejemplopodemosverqueelmcd(9,6)es3yque3x18=54=9x6
6.10.
Ejemplos de aplicacio´n
Sedeseaconocersiunnu´meroxconunacantidadded´ıgitosquenocabenenunavariablede64bitssedesea
sabersiesdivisibleporunnu´meroenterom.
Enesteproblemanoesposiblehallarx%mporquexnopuederepresentarseenunavariablenume´rica.Para
resolveresteproblemahayquerepresentarxcomounacadenadetexto,recomponerelnu´meroaplicandolas
propiedadesdelaaritme´ticamodular.Lasecuenciadepasosescomosigue:
1. Definirunvariablerparaelresultado
2. Tomarloscaracteresd enordendelprimeroalultimoyparacadaunohacer
i
3. r = 10+d %m
i
∗

6.11 Ejercicios 133
4. Parafinalizarretornarr%m
Elco´digoescomosigue:
public class Divisibilidad
{
public static void main(String [] args)
{
String x= ”123456789987654321012”;
int m=1007,r=0;
for ( int i =0;i<x. length (); i++)
{
r=r 10+(x.charAt(i) ’0’); // restamos el cero para
∗ −
// convertir de ascii a decimal
r=r%m;
}
System. out . println (”Respuesta: ”+(r%m));
}
}
6.11.
Ejercicios

134 Cap´ıtulo6 Aritme´ticaBa´sica
6.11.1.
JV-1091Divisibilidad
Seledara´ndosnu´merosnaturalesayb.Sutareaesverificarsiaesdivisibleporb,obesdivisiblepora.
Entrada
Seledara´nmuchoscasosdeprueba.Laentradaconstadedosnu´merosnaturalesaybnomayoresa100.
Salida
Existentresposiblesrespuestas.
Si a es divisible por b imprimir: "a es divisible por b".
Si b es divisible por a imprimir: "b es divisible por a".
Losvaloresdeaybdependendelaentrada.
Siningunodeloscasossedaimprimir:-1.Imprimirlarespuestaenunasolalinea.
Ejemplosdeentrada Ejemplosdesalida
5 25 25 es divisible por 5
52 2 52 es divisible por 2
5 13 -1

6.11 Ejercicios 135
6.11.2.
JV-1269Fracciones
Sedicequedosfraccionessonigualessielnumeradoryeldenominadordelasdosfraccionessoniguales,
porejemplo33/15esiguala11/5yaquesimplificando33/15tenemos11/5queesigualalasegundafraccio´n.
Dadodosfraccionesdeterminarsiestossoniguales.
Entrada
Laentradavienedadaporvarioscasosenunamismaentrada.Cadal´ıneadelaentradarepresentauncaso.
Cadacasoconsisteencuatronu´merosenteroslosdosprimerosn1yd1sonlosvaloresdelaprimerafraccio´n
siendo n1 el numerador y d1 el denominador, siguen n2 y d2 siendo los valores de la segunda fraccio´n
donde n2 es el numerador y d2 el denominador (1 n1,n2,d1,d2 1000) la entrada termina cuando
≤ ≤
n1=d1=n2=d2=0.
Esdecir,losu´ltimos4nu´merosdelaentradasera´n0syestecasorepresentaelfindelosdatosdeentraday
nodebeserprocesado.
Salida
Imprimir=silasfraccionessonigualescasocontrarioimprimir!=.
Ejemplosdeentrada Ejemplosdesalida
33 15 11 5 =
7 8 11 2 !=
0 0 0 0

136 Cap´ıtulo6 Aritme´ticaBa´sica
6.11.3.
JV-1275CuatroD´ıgitos
Buscarylistartodoslosnu´merosdecuatrod´ıgitosenlanotacio´ndecimalquetienenlapropiedaddequela
sumadesuscuatrod´ıgitosesigualalasumadesusd´ıgitoscuandoserepresentanennotacio´nhexadecimal
(base 16) y tambie´n es igual a la suma de sus d´ıgitos cuando se representan en notacio´n duodecimal (12
base).
Por ejemplo, el nu´mero 2991 tiene la suma de d´ıgitos (decimales) 2 + 9 + 9 + 1 = 21. Puesto que
2991 = 1 1728+144 8+9 12+3, su representacio´n es duodecimal 1893 , y estas cifras tambie´n
12
∗ ∗ ∗
suman 21. Sin embargo, en hexadecimal, 2991 es BAF16 y 11+10+15 = 36, por lo que 2991 debe ser
descartadoporsuprograma.
Elnu´merosiguiente(2992),sinembargo,tienecifrasquesuman22enlastresrepresentaciones(incluyendo
BB016),porloque2992deber´ıaestarenlasalidadelalista.(Noqueremosquelosnu´merosdecimalescon
menosdecuatrod´ıgitos,excluyendoceros,demodoqueconducen2992eslaprimerarespuestacorrecta.
Lasalidaescomosigue:
2992
2993
2994
2995
2996
2997
2998
2999
...
Entrada
Nohaydatosdeentrada
Salida
Enlasalidaescribaunnu´meroencadal´ıneadeacuerdoalosolicitado.

6.11 Ejercicios 137
6.11.4.
JV-1281DivisoresenOrden
EscribaunprogramaparaimprimirtodoslosdivisoresdeunnA˜omeroenordenespecA˜fico.Tomeencuenta
quetodoslosdivisoressonmenoresalaraA˜zcuadradaden.
Entrada
Laentradaconsistedeunnumeronaturalnentre1y109.
Salida
ParacadanA˜omeronaturalnimprimatodoslosdivisoresdenenorden.
Ejemplosdeentrada Ejemplosdesalida
200 Divisores de 200: 1 2 4 5 8 10 20 25 40 50 100 200
6 Divisores de 6: 1 2 3 6
1 Divisores de 1: 1
100 Divisores de 100: 1 2 4 5 10 20 25 50 100
999999998 Divisores de 999999998: 1 2 691 1382 723589 1447178
999999937 Divisores de 999999937: 1 999999937

138 Cap´ıtulo6 Aritme´ticaBa´sica
6.11.5.
JV-1389SumadeD´ıgitos
Escribaunprogramaqueleaunnu´meroeimprimalasumadesusd´ıgitos.
Entrada
La entrada consiste de varios nu´meros, cada nu´mero tiene m´ınimo un d´ıgito y ma´ximo 50 d´ıgitos. Cada
nu´merovieneenunal´ınea.Laentradaterminacuandonohayma´sdatos.
Salida
Paracadanu´meroimprimalasumadesusd´ıgitosconelformatodelejemplo.
Ejemplos de entrada
29
1234567890123456789
Ejemplos de salida
La suma de los digitos de 29 es 11
La suma de los digitos de 1234567890123456789 es 90

6.11 Ejercicios 139
6.11.6.
JV-1395FactorialdeNOtraVez
Elfactorialdensedefinecomon(n 1)(n 2)...,1.Porejemploelfactorialde5es5x4x3x2x1=120.
− −
Dadounnu´merontepidenhallarelnu´meroded´ıgitosquetendra´nfactorial.Enelejemplo,elfactorialde5
tiene3d´ıgitos.
Entrada
La entrada consiste de mu´ltiples casos de prueba. Cada caso de prueba consiste en un nu´mero n menor a
10,000,001.Laentradaterminacuandonohayma´sdatos.
Salida
Lasalidaconsistedeunnu´meroencadal´ıneaconelnu´meroded´ıgitosquetieneelfactorialden.
Ejemplosdeentrada Ejemplosdesalida
5 3
7 4
10 7

140 Cap´ıtulo6 Aritme´ticaBa´sica
6.11.7.
JV-1399InversoFactorial
Se define al factorial de un nu´mero N, como el producto de todos los nu´meros entre 1 a N: N! =
1 2 3 4 ... N con0!=1.
∗ ∗ ∗ ∗ ∗
Porejemplo5!=1 2 3 4 5=120
∗ ∗ ∗ ∗
Lo que se pide en este problema, como el t´ıtulo dice, es calcular el inverso del factorial, en otras palabras
encontrarunnu´merotalqueaplicandoelfactorialesigualalnu´merodelaentrada.
Porejemplo:elinversode120es5,yaque5!=120,elinversode6es3yaque3!=6
Entrada
Laprimeral´ıneaindicaelnu´merodecasosdeprueba.
Consta de varios nu´meros que tienen entre 1 y 106 d´ıgitos, estos son factoriales va´lidos. Los nu´meros son
mayoresa1.
Salida
Paracadanu´meroquerecibasenlaentradalecorrespondeunal´ıneaenlasalida,queeselca´lculodelinverso
delfactorial.
Ejemplosdeentrada Ejemplosdesalida
2 5
120 3
6

6.11 Ejercicios 141
6.11.8.
JV-1412Divisibilidad-1
Tedanunasecuenciadend´ıgitosdecimales.Lasecuencianecesitaserparticionadaenunaomassecuencias
contiguastalquecuandoestasubsecuenciacuandoesinterpretadacomounnu´merodecimalesdivisiblepor
m.
Sutareaeslistarestasparticiones.Dosparticionessondiferentessilasubicacionesdelasubsecuenciason
diferentes.
Enelejemplonospidenlassecuenciasquesondivisiblespor3delasecuencia12345.
Estassecuenciasseobtienendividiendolasecuenciaen12,3y45.
Entrada
Laentradaconsistededosl´ıneas.Laprimeral´ıneacontieneunnu´meroentero2 M 109.Lasegunda
≤ ≤
l´ıneacontieneunacadenaded´ıgitoscon2 n 300000caracteres.
≤ ≤
Salida
Enlasalidaescribaestascadenas.
Ejemplosdeentrada Ejemplosdesalida
3 12
12345 3
45

142 Cap´ıtulo6 Aritme´ticaBa´sica
6.11.9.
JV-1415Pantalla
Tehascompradounnuevocelular,conunapantalladenxmdondendenotalaalturaymdenotaelancho.
Quieresdisen˜arunprogramaparapintarlapantalla,conCcolores.Sequierepintarregionesrectangulares
conuncolordiferente.Tambie´nsequiereusartodosloscolores.
Loquesequiereesencontrarelnu´meroderegionesrectangularesquesepuedenpintar.Enotraspalabras,
encontrartodoslosparesx,ydetalmaneraquesepuedapintarunaseccio´nx,yenlapantallaconccolores.
Soloseconsideraunasolaorientacio´ndeltele´fono.Estosignificaquenolopuederotar.Estoesquelaaltura
nyelanchommantienensuvalorynuncaseintercambian.
Entrada
Laentradaconsistedemu´ltiplescasosdeprueba.Cadacasodepruebacontienetresenterosseparadospor
unespacioquesonn,m,c,(1 n,m,c 106).
≤ ≤
Salida
Paracadacasodepruebaimprimaunenteroconelnu´merodediferentestaman˜osdea´rearectangularesque
sepuedendibujar.
Ayuda
Casodeprueba1.Todoslosposiblesparesdondeseutilizantodosloscoloressondedimensiones(2,6),(3,
4)y(4,3).Veaqueela´rearectangulardedimensio´n(1,12)nopuedeserpintadaporque12¿6,dadoque12
excedeelanchodelapantalla.
Casodeprueba2.Noexisteningu´na´rearectangularcon10diferentespixelespintados.
Ejemplosdeentrada Ejemplosdesalida
4 6 12 3
3 3 10 0

6.11 Ejercicios 143
6.11.10.
JV-1431Casisonfibos
Todo el mundo conoce la serie de Fibonacci: 1,1,3,5,8,13,21,... En este caso estamos interesados
en series parecidas mo´dulo M, pero que inician en te´rminos distintos al Fibonacci original por ejemplo
2,6,8,14,22,36,... o 9,11,20,31,51,... Debes imprimir el n-e´simo te´rmino mo´dulo M de una de esta´s
series.
Entrada
Setedara´ unnu´meroN(1 N 10000)eln-e´simote´rminoquedebesimprimir,M(a,b<M 1000)el
≤ ≤ ≤
mo´duloydosnu´merosa,b(1 a,b 1000)loste´rminosinicialesdelaserie.
≤ ≤
Ejemplosdeentrada Ejemplosdesalida
4 10 1 7 5

144 Cap´ıtulo6 Aritme´ticaBa´sica
6.11.11.
JV-1432:K-sumatoria
SetepidequecalculeslasumatoriadelosprimerosXmu´ltiplosdeK,mo´duloM.
PorejemploparaX =3,K =6,M =1000.
suma=6+12+18=36(36%1000=36)
Entrada
Setedara´n3nu´merosX(1 X 10000)K(1 K 100)yM(1 M 1000).
≤ ≤ ≤ ≤ ≤ ≤
Salida
Imprimirelresultadodelasumatoriamo´duloM.
Ejemplosdeentrada Ejemplosdesalida
3 6 1000 36

7
Arreglos unidimensionales - vectores
7.1.
Definicio´n
Unvectoroarregloesunaestructuradedatosquepermitealmacenarvaloressecuencialmenteenlamemoria
de la computadora. Se utiliza como contenedor para almacenar datos, en lugar de definir una variable por
cadadato.
Todos los datos deben ser del mismo tipo. No se pueden mezclar tipos de datos.Los valores se colocan en
secuenciaapartirdelaposicio´ncero.
Lasintaxisparadefinirunvectores:
1. Sedefineeltipodedatoseguidode[]queindicaquesetratadeunvector.
2. Sedefineelnombredelavariable.
3. Secolocaels´ımboloigualseguidodenewyeltipodedato.
4. Finalmentesecoloca[]coneltaman˜odefinidoentreamboscorchetes.
Veamosalgunosejemplos:
int[]vector=newint[8];
Estadefinicio´ncreaunaestructuraquedefine8elementosenteroscontiguos.Elnombrevectoresladireccio´n
dondeseencuentranlosvaloresdelaestructuradedatos.
Lafigura7.1muestracomohasidodefinidoelvector.
Vector
int [] vector = new int [n]
0
1
2
3
4
5
6
7
8
Figura 7.1 Definicio´ndeunvector
Sidefinimosunvectordecadenas,lasintaxises:
145

146 Cap´ıtulo7 Arreglosunidimensionales-vectores
String[]vector=newString[8];
Enestecaso,cadaelementodelvectoresladireccio´ndelamemoriadondeseencuentralacadena.
Lafigura7.2muestracomohasidodefinidoelvectordecadenas. Paradefinirunvectorconvaloresiniciales
Vector
String [] vector = new String [n] Cadena 0
0
1
2 Cadena 1
3
4
5
6
7
8
Cadena 8
Figura 7.2 Definicio´ndeunvectordecadenas
elprocedimientoescomosigue:
1. Sedefineeltipodedatoseguidode[]queindicaquesetratadeunvector
2. Sedefineelnombredelavariable
3. Secolocaels´ımboloigualseguidodeun
{
4. Secolocantodoslosvaloresseparadosporunacoma
5. Seterminacon
}
Comoejemplodefinamosunvectordeenteros:
int[]vector= 1,10,5,15 ;
{ }
Cuandolosvaloresdeunvectorseencuentraenunacadenaseutilizaelme´todosplitdelaclaseString.Por
ejemplo:
String primos = "2, 3, 5, 7, 11";
int p= primos.split(",");
Aca´ elme´todosplitindicaquehaymu´ltiplesvaloresdelimitadosporunacoma.
7.2.
Recorrido
Cada uno de los elementos de un vector se acceden por la posicio´n donde esta´ almacenado el valor que
queremosacceder.Consideremosladefinicio´n:
int[]v= 1,10,5,15 ;
{ }
Paraaccederacualquiervalorseescribeelnombredelavariableseguidode[]conelnu´merodeelemento
quequeremosacceder.Veamosv[0]=1,v[3]=15.

7.3 Valoresiniciales 147
El taman˜o del vector se almacena en la propiedad length. Note que no utilizamos los pare´ntesis en las
propiedades,enlosvectoresnoesunme´todo.
Paralistarloselementosdelvectordefinido,podemosutilizarunfor
for (int i =0; i< v.length;i++)
System.out.println(v[i]);
Los´ındicesdelvectorvandesde0hastalength 1.Lacantidaddevaloreseslength.Noesposibleacceder
−
avaloresfueradelosl´ımitesdeunvector.
Unasegundaformaderecorrerunvectoresutilizandolainstruccio´nforeach.Lasintaxisescomosigue:
for (tipo variable: vector) {
instrucciones
}
Lo que indica es que sequiere recorrer todos los elementos de un vector ycada uno de los elementos sera´
colocadoenlavariable,iteracio´nporiteracio´n.Enco´digodelejemploanteriores:
for (int i: v)
System.out.println(i);
Comovenotuvimosquehacerunareferenciaindividualacadaelementodelvector.
7.3.
Valores iniciales
Cuandodefinimosunvectorlosvaloresinicialesquetieneson:
Cerocuandosonvaloresnume´ricos
Sisonreferenciascomoelcasodelascadenastomaelvalornull
Sisonvaloresbooleantomaelvalorfalse
7.4.
Ejemplos de aplicaciones
Paraejemplificarelusodevectoresvamosahallaralgunosindicadoresestad´ısticost´ıpicos:media,varianza,
moda,ma´ximo.
1. Hallarlamedia.Lafo´rmuladelamediaes:
n x
m= i=1 i
n
P
Definiremosunvectorparaalmacenarnvalores,elrecorridodelmismosera´de0hastan ainclusive.
−
Paraestelosejemplossiguientescolocaremosunvectorconvaloresconstantes.Elco´digoescomosigue
import java . util .Scanner;
public class Media
{
public static void main(String [] args)
{
int [] x= 9,4,8,3,7,3,5,2,4,1,2,5,6,1,2,2,4,4,4,8, ;
{ }

148 Cap´ıtulo7 Arreglosunidimensionales-vectores
double m=0.0;
int suma=0;
for ( int i=0; i<x. length ; i++)
{
suma+=x[i ];
}
m=(double)suma/x. length ;
System. out . println (m);
}
}
2. Hallarlavarianza.Lavarianzasecalculaconlafo´rmula:
n (m x )2
v2 = i=1 − i
n
P
Pararesolvere´steproblemadebemoshacerrecorrerdosveceselvectorunavezparahallarlamediam
ylasegundaparahallarlavarianza.Elprogramaescomosigue:
import java . util .Scanner;
public class programa2
{
public static void main(String [] args)
{
int [] x= 9,4,8,3,7,3,5,2,4,1,2,5,6,1,2,2,4,4,4,8, ;
{ }
double m=0.0;
double v=0.0;
int suma=0;
for ( int i=0; i<x. length ; i++)
{
suma+=x[i ];
}
m=(double)suma/x. length ;
suma=0;
System. out . println (”Media = ”+m);
for ( int i=0; i<x. length ; i++)
{
suma+=(m x[i ]) (m x[i ]);
− ∗ −
}
v=Math. sqrt (suma)/x. length ;
System. out . println (”Varianza = ”+v);
}
}
3. Hallarelma´ximo.Parahallarelvalorma´ximo,primerodefinimoselma´ximoconelvalorma´spequen˜o
que se puede almacenar. Luego debemos recorrer el vector y cada vez comparar con el ma´ximo y
almacenarelvalormayor.Elsiguienteprogramahallaelma´ximo:
import java . util .Scanner;
public class Maximo
{
public static void main(String [] args)
{
int [] x= 9,4,8,3,7,3,5,2,4,1,2,5,6,1,2,2,4,4,4,8, ;
{ }
int max=Integer .MIN VALUE;

7.4 Ejemplosdeaplicaciones 149
for ( int i=0; i<x. length ; i++)
{
max=Math.max(max,x[i ]);
}
System. out . println (”Ma´ximo = ”+max);
}
}
4. Hallarlamoda.Lamodasedefinecomoelvalorquema´sserepite,paraestoharemosdosprocesos.El
primero para hallar las frecuencias de repeticio´n de cada uno de los elementos de x. La segunda para
hallarelma´ximodeestarepeticiones.
Parahallarlasfrecuencia,esdecir,cuantasvecesocurrecadaelementodexdefinimosunvectorf donde
enf[0]servira´paracontarcuantasvecesapareceel0,f[1]parael1,as´ısucesivamente.Hemosdefinido
f de taman˜o 10 porque sabemos que ningu´n valor excede a 10 valores. La instruccio´n f[x[i]] + +
incrementaelvectordefrecuenciasencadaiteracio´n.
La segunda parte es la que halla el ma´ximo. Con el mismo algoritmo anterior, almacenando junto al
ma´ximolaposicio´ndondeseencuentra.Laposicio´nrepresentalamoda.Enelsegundocicloelrecorrido
essobreeltaman˜odef.Elprogramaresultantees:
import java . util .Scanner;
public class Moda
{
public static void main(String [] args)
{
int [] x= 9,4,8,3,7,3,5,2,4,1,2,5,6,1,2,2,4 ;
{ }
int [] f= new int [10];
for ( int i=0; i<x. length ; i++)
{
f[x[i ]]++;
}
int max=Integer .MIN VALUE;
int moda=0;
for ( int i=0; i<10;i++)
{
if (f[i]>max)
{
max=f[i ];
moda=i ;
}
}
System. out . println (”Moda = ”+moda);
}
}
EnesteejemplonoesposibleutilizarMath.maxporquehayquealmacenardosvalores.
5. LasecuenciadeRecaman.Losprimeroste´rminosdelasecuenciadeRecamanson:
S = 0,1,3,6,2,7,13,20,12,21,11,22,10,...
{ }
Lasecuenciaseconstruyecomosigue:
a) Sin>0yelnu´meronoestaincluidoenlasecuenciaentoncesS n =S n−1 n
−
b) Sin>0yelnu´meroyaestaincluidoenlasecuenciaentoncesS
n
=S n−1+n

150 Cap´ıtulo7 Arreglosunidimensionales-vectores
ParaestodefinimosunvectorS,elprimervalorn = 0tomaelvalordeS = 0.Paraelsegundovalor
0
n = 1,noestaincluidoenlasecuenciaporloqueS n = S n−1 n,sinembargoS 0 1estafueradel
− −
vector porloquetomamos elsegundo casoS n = S n−1 +ndedonde S 1 = S 0 +1.Cuando n = 2,
vemos que el dos no esta en la secuencia por lo que tomamos S = S +2 = 3 EL programa para
2 1
generarlasecuenciaes:
public class Recaman
{
public static void main(String [] args)
{
// arreglo para la secuencia
int [] s=new int [100];
// arreglo para saber si esta en la secuencia
boolean [] p=new boolean[100];
s[0]=0;
for( int i = 1; i < 20; i++)
{
s[i] = s[i 1] i ;
− −
if ((s[i] > 0) && !p[s[i ]]) // Si positivo y no esta
p[s[i ]] = true ; // esta en la secuencia
else
{
s[i] = s[i 1] + i ;
−
p[s[i ]] = true ;
}
}
System. out . println (Arrays . toString (s ));
}
}
6. Veamosunejemploma´scomplejo.Setratadesumarlospuntosdeunapartidadebolos(bowling).En
un juego de bolos un jugador tiene 10 oportunidades de anotar en el transcurso de un juego. Cuando
lanza la bola, puede voltear 10 palos si voltea todos. En este caso se contabiliza 10 ma´s lo que haya
obtenidoensussiguientesdosjugadas.Cuandonovolteatodoslospalos,seanotalacantidaddepalos,
luegosehaceunsegundolanzamientoyseagregalacantidaddepalosquevolteo.Siene´stasegunda
oportunidadcompletalos10palosvolteados,seagregaloqueobtengaensusiguienteentrada.
Porejemplo5,2,3,4significaqueprimerovolteo5palos,luego2.Ene´staentradatiene7puntosensu
segundaentradatiene3+4 = 7puntos.Veamosotrocaso10,5,2enestecasoenlaprimeraentrada
volteolos10palos,porloqueelpuntajeparaestaentradaes10+5+2=17.Enlasiguienteentrada
tiene5+2=7acumulandohastaestemomento24puntos.Silosdatosson7,3,5,2,significaqueensu
primeraentradavolteolos10palosendosintentos,porloqueelpuntajesqueseasignaes7+3+5=15,
y no acumula los u´ltimos 2 puntos. Dada la lista de todos los palos volteados en un juego, calcular el
puntajefinal.
Expliquemoselprogramasiguiente:
import java . util .Arrays;
import java . util .Scanner;
public class programa2
{
public static void main(String [] args)
{
int [] x= 5,2,10,9,0,8,1,5,5,10,6,4,4,2,9,1,10,10,10 ;
{ }

7.4 Ejemplosdeaplicaciones 151
Figura 7.3 Juegodebolos
// int [] x= 10,10,10,10,10,10,10,10,10,10,10,10 ;
{ }
int [] puntosJugada= new int [10];
int jugadas=0, i=0;
while (jugadas < 10)
{
if (x[i]==10)
{
puntosJugada[jugadas]+=x[i+2]+x[i+1]+10;
i++;
jugadas++;
}
else
if ((x[i]+x[i+1])<10)
{
puntosJugada[jugadas]+=x[i]+x[i +1];
i=i+2;
jugadas++;
}
else
{
puntosJugada[jugadas]+=x[i+2]+10;
i=i+2;
jugadas++;
}
}
int suma=0;
for ( int j : puntosJugada)
suma+=j ;
System. out . println (”Datos iniciales ”+Arrays . toString (x));
System. out . println (”Puntos por jugada ”+Arrays . toString (puntosJugada ));
System. out . println (”Puntaje final ”+suma);

152 Cap´ıtulo7 Arreglosunidimensionales-vectores
}
}
Primerohemosdefinidounvectordondeseestableceelpuntajecorrespondienteacadajugada,lode-
nominamospuntosJugada,detaman˜o10dadoquesolosepuedejugar10veces.Tambie´nestablecemos
un´ındicejugadaqueseincrementaenunoporcadajugada.
Secomparaprimerosiderribo´10palos,encuyocasosesumalosdosvaloressiguientesyseincrementa
el ´ındice jugada en uno, y el ´ındice que recorre el vector en uno. Luego vemos si hizo 10 en dos
lanzamientos,encuyocasoseincrementaelvalordelpro´ximolanzamiento,yseincrementaelcontador
querecorreelvectorendos.Enotroscasosseincrementaelnu´merodepalosderribados.
Elresultadoqueseobtienees:
Datos iniciales [5, 2, 10, 9, 0, 8, 1, 5, 5, 10, 6, 4,
4, 2, 9, 1, 10, 10, 10]
Puntos por jugada [7, 19, 9, 9, 20, 20, 14, 6, 20, 30]
Puntaje final 154
7.5.
M´etodos disponibles para vectores
ParaelmanejodevectoresexistelaclaseArraysquetienelossiguientesme´todos.
Metodo Descripcio´n
Arrays.binarySearch(a,key) Buscaelvalorkeyenunvectoradevuelvelaposicio´ndondese
encuentrao 1sinoexiste.
−
Arrays.copyOf(original,longitud) Copiaelvectororiginalenfuncio´nalalongitudaotrovector
Arrays.equals(a,a2) Devuelveverdaderosilosdosvectoressonigualesofalso
Arrays.fill(a,val) Llenaelvectoraconelvalespecificado
Arrays.sort(a) Ordenaelvectoraenformaascendente
Arrays.toString(a) Convierteelvectoraunacadena
7.6.
Ejercicios

7.6 Ejercicios 153
7.6.1.
JV-1397:DosUnos
Dadounnu´meropositivonimprimalosprimerosnenterospositivosconexactamentedosbitsenuno,ensu
representacio´nbinaria.
Ejemplo:Entrada:n=3
Salida:356
Losprimeros3nu´meroscondosbitsenunoson:3(0011),5(0101)y6(0110)
Entrada:n=5Salida:35691012
Sugerencia: Para lograr la eficiencia NO convierta los nu´meros a binario para contar el nu´mero de unos.
Utilicepotenciasdedosparagenerarlosnu´meros.
Entrada
Laentradaconsistedemu´ltiplescasosdeprueba.Cadacasodepruebaconsistedeunnu´meromayora0y
menor400yterminacuandonohaymascasosdeprueba.
Salida
Imprimalosprimerosnenterospositivosconexactamentedosbitsenuno
Ejemplosdeentrada Ejemplosdesalida
3 3 5 6
5 3 5 6 9 10

154 Cap´ıtulo7 Arreglosunidimensionales-vectores
7.6.2.
JV-1214:GolfClub
Un campo de golf se compone de 18 canchas de ce´sped conocido como hoyos. El objetivo del jugador
consisteengolpearunapelotaconsupalodetalmaneraquevayadeunpuntoespecificadoenunextremo
delacanchaaunpuntoespecificadodenominadohoyo,yhacerloconelmenornu´merodegolpes.Asociado
concadahoyo(cancha)existeunnu´meropositivodenominadopar,queeselnu´merodegolpesqueseespera
queungolfistacompetenterealiceparacompletarelhoyo.
Eldesempen˜odeunjugadorenunhoyoesta´ descritaporunafrasequedependedelnu´merodegolpesque
tuvoenrelacio´nalpar.Hacerunbogey,porejemplo,significaqueeljugadorhacompletadounhoyoenun
golpe ma´s que el valor nominal, y un doble bogey es de dos golpes sobre par. Dos golpes bajo par, por el
contrario,esuneagle.
Elsiguienteesundiccionariocompletodefrasesusadasenelgolfparareferirsealdesempen˜odeungolfista:
triplebogey.-tresgolpessobrepar
doublebogey.-dosgolpessobrepar
bogey.-ungolpesobrepar
par.-exactamentepar
birdie.-ungolpebajopar
eagle.-dosgolpesbajopar
albatross.-tresgolpesbajopar
holeinone.-exactamenteungolpe
LosadministradoresdelclubdeGolflehancontratadoparaponerenpra´ctica,unsistemadepuntuacio´nque
traduzcalajergadearribaparahallartotalnume´rico.
Entrada
Laentradaconsistedevarioscasosdeprueba.Enlaprimeral´ıneadecadacasodepruebaseingresaunvector
de18elementosconelvalornume´ricodelparparacadaunodelos18hoyos.
Lassiguientes18l´ıneastienenlosresultadosparacadahoyoexpresadosutilizandoelvocabularioanterior-
mentedescrito.
Salida
Paracadacasodepruebaescribaunal´ıneaconelnu´merototaldegolpesqueeljugadortuvoquehacer.
Ejemplos de entrada
1 1 1 1 1 1 1 1 1 5 5 5 5 5 5 5 5 5
bogey
bogey
bogey
bogey

7.6 Ejercicios 155
bogey
bogey
bogey
bogey
bogey
eagle
eagle
eagle
eagle
eagle
eagle
eagle
eagle
eagle
3 2 4 2 2 1 1 1 3 2 4 4 4 2 3 1 3 2
eagle
birdie
albatross
birdie
birdie
par
hole in one
par
eagle
birdie
albatross
albatross
albatross
birdie
eagle
hole in one
eagle
birdie
Ejemplos de salida
45
18

156 Cap´ıtulo7 Arreglosunidimensionales-vectores
7.6.3.
JV-1294:Sumaenrango
Setieneunalistadenu´merosytepidenhallarlasumadetodoslosnu´merosqueesta´nentrelasposicionesa
yb(incluidosayb).Sesabequelasumanoexcedeunnumeroentero.
Entrada
La entrada consiste de mu´ltiples casos de prueba. La primera l´ınea contiene un nu´mero N que indica el
nu´merodecasosdeprueba.Cadacasodepruebaconsistededosl´ıneas,laprimeral´ıneatieneunnumeroM
querepresentalacantidaddenu´merosquehayqueleerylosnu´merosa,bquesonmenoresaM.Lasegunda
l´ıneacontienelosMnu´merosseparadosporunespacio.
Salida
Porcadacasodepruebaescritaenunal´ınealasumadelosnu´merosqueesta´nentreaybinclusive.
Ejemplosdeentrada Ejemplosdesalida
3 9
7 1 3 -4
1 2 3 4 5 6 7 -1
10 8 9
9 8 7 6 5 4 3 2 1 -5
5 0 0
-1 -3 5 3 1

7.6 Ejercicios 157
7.6.4.
JV-1402:CortandoPostes
Untrabajadordescuidadohaplantadovariospostesenunafilaparaconstruirunacerca.Todosellosdeben
tener la misma altura pero fueron cortadas en diferentes taman˜os. El propietario no quiere solamente que
todoseste´nalamismaalturatambie´nquierequelaalturasealama´saltaposible.Nuestratareaescortarlas
cimasma´saltasdelospostesypegarlascomotapasenlapartesuperiordelasma´scortas.Paraello,primero
ordenarlospostesdelma´saltoalma´sbajo,yprocedercomosigue:
1. Cortarlapuntadelpostema´salta,dejandoasualturaigualalaalturamediadelospostes(porloqueel
postenosecortama´s).
2. Pegarestapiezaenlapartesuperiordelasma´scortasdelposte.
3. Reordenar los postes, y continuar desde el primer paso hasta que todos los postes sean de la misma
altura.
Escribaunprogramaquelealaalturadepostesydevuelvaelnu´merodecortesnecesariosparaquetodoslos
posteseste´nalamismaalturamedianteelalgoritmodescrito.
Entrada
Laentradaconsisteenunlotedeenterosentre[1 50]losmismosrepresentanlaalturadelospostesdela
−
cerca,laalturaesta´ entre1 alturaposte 1000,segarantizaqueelpromediodelaalturadelospostes
≤ ≤
esunvalorentero.
Laentradaterminacuandonohayma´sdatos.
Salida
Para cada caso de entrada mostrar el nu´mero de cortes necesarios para dejar los postes de la cerca a una
mismaaltura.
Ejemplosdeentrada Ejemplosdesalida
2 1
1 3 0
3 2
10 10 10 7
4 5
1 1 3 3
8
10 10 10 10 10 10 10 18
10
10 1 9 2 8 3 7 4 6 10

158 Cap´ıtulo7 Arreglosunidimensionales-vectores
7.6.5.
JV-1405:EvaluandoPromedios
Paraeldiplomadebachilleratointernacional(IB),alosestudiantesselesasignaunanotancon1 n 7,
≤ ≤
basadoenexa´menestomadosalfinaldelasecundaria.Desafortunadamente,estosexa´menesnuncaesta´na
tiempoparalasadmisionesenlasuniversidades.
ParaabordaresteproblemalosprofesoresdelIBtienenlanecesidaddepronosticarlasnotasqueobtendra´n
los estudiantes en sus exa´menes. Estas predicciones tienen un impacto muy fuerte en el futuro de los
estudiantesensusposibilidadesdeingresaralauniversidad.
Sequierequerealiceunprogramaparaevaluarlaeficienciadelaspredicciones.
Porejemplo:
Alumno Prediccio´n Nota Diferencia
1 1 3 2
2 5 5 0
3 7 4 3
4 3 5 2
Parahacerestaevaluacio´nseimprimira´ 7porcentajescomonu´merosenterosquerepresentanelporcentaje
de notas que tuvieron diferencia de 0, de 1, de 2, sucesivamente hasta 6. En el ejemplo la respuesta es
2505025000
Entrada
Laentradaconsistedemu´ltiplescasosdeprueba.Laprimeral´ıneadecadacasodepruebacontieneelnu´mero
denotasncon1 n 50.Lasegundal´ıneacontendra´ lasnnotaspronosticadasseparadasporunespacio.
≤ ≤
Laterceral´ıneatendra´ lasnnotasreales.Laentradaterminacuandonohaymasdatosenlaentrada.
Salida
Lasalidason7nu´merosenterosenunasolal´ıneaconlosporcentajesmencionados.
Ejemplos de entrada
4
1 5 7 3
3 5 4 5
3
1 1 1
5 6 7
1
3
3
23
1 5 3 5 6 4 2 5 7 6 5 2 3 4 1 4 6 5 4 7 6 6 1
5 1 3 2 6 4 1 7 5 2 7 4 2 6 5 7 3 1 4 6 3 1 7

7.6 Ejercicios 159
Ejemplos de salida
25 0 50 25 0 0 0
0 0 0 0 33 33 33
100 0 0 0 0 0 0
17 13 21 17 21 4 4

160 Cap´ıtulo7 Arreglosunidimensionales-vectores
7.6.6.
JV-1406:Promedios
El municipio ha tomados exa´menes a los estudiantes del colegios y ha obtenido los resultados de sus
habilidadesverbalesynume´ricas.Lepidendecircuantosestudiantesesta´npordebajodelpromedio.
Para hallar el promedio se deben sumar los resultados de las habilidades nume´ricas y verbales de cada
estudiante.
Porejemplotenemoscuatroestudiantesconhabilidadesverbales200,250,700,700yhabilidadesnume´ricas
400,400,400,400, el promedio es (600+ 650+ 1100+ 1100)/4=862.5 por lo que dos estudiantes esta´n por
debajodelpromedio.
Entrada
Laentradaconsistedevarioscasosdeprueba.Cadacasodepruebaconsistedetresl´ıneas.Laprimeral´ınea
contiene el nu´mero de estudiantes. La segunda l´ınea contiene los resultados obtenidos en sus habilidades
verbales.Laterceral´ıneacontienelosresultadosobtenidosensushabilidadesnume´ricas.Laentradatermina
cuandonohayma´sdatos.
Salida
Porcadacasodepruebaescribaelnu´merodeestudiantesqueesta´npordebajodelpromedio.
Ejemplosdeentrada Ejemplosdesalida
4 2
200 250 700 700 0
400 400 400 400 0
2 6
500 400
300 400
1
293
799
7
400 400 400 400 400 400 401
400 400 400 400 400 400 400

7.6 Ejercicios 161
7.6.7.
JV-1407:Cordillera
EnBoliviatenemosmu´ltiplesmontan˜as.Dadalospuntosdealturadeunaimagensimplificada,contarcuantas
picosexistenenlaimagen.
Dadoquetodoslosnu´merosconsecutivossondiferentestenemoslossiguientescasos:
a)123b)321c)132d)213
Enloscasosayb,tenemosunarectapendiente,as´ıquenopodemoscontarcomounpicoenlaimagen.El
elcasocsitenemosunpico.
/\
/ \
/
Enelcasod,notenemosunpico,sinootramontan˜aquecomienza,as´ıquenolopodemoscontarcomoun
pico.
/
\ /
\/
Entrada
La entrada consiste de varios casos de prueba Q. Cada caso de prueba tiene: El nu´mero de puntos N(N
≤
1000000),elprimeroyu´ltimotienenelvalor0.SiguenNalturash 0 1000.
i
≥ ≤
Dosalturasconsecutivassondiferentes
Salida
Cuantospicoshayenelgra´fico
Ejemplosdeentrada Ejemplosdesalida
1 3
9
0 10 0 8 0 3 4 5 0

162 Cap´ıtulo7 Arreglosunidimensionales-vectores
7.6.8.
JV-1500:ArrayPal´ındrome?
Unacadenaespal´ındromesipuedeserleidaigualdeatrashaciaadelanteydeadelantehaciaatras.
La definicio´n de pal´ındrome tambie´n se puede extender hacia arreglos, para este problema te pedimos que
verifiquessilasecuenciadevaloresdelarraypuedeserleidadelamismaformadeatra´shaciaadelanteyde
adelantehaciaatra´s.
Porejemploelarray[1,23,1]esunarraypal´ındrome,peroelarray[123,3,21]noloes.
Entrada
Enlaprimeral´ıneadelaentradaconsisteenunnu´meroenteron(1 n 100)
≤ ≤
Enlasegundal´ıneavendra´nlosnelementosdelarray.
Salida
ImprimeSIsiesqueelarrayespal´ındromeyNOcasocontrario.
Ejemplosdeentrada Ejemplosdesalida
5 SI
1 32 23 32 1

7.6 Ejercicios 163
7.6.9.
JV-1520:SucesiondeFarey
LaSucesio´ndeFareyesunadeesascuriosidadesmatema´ticasalavezllenasdebellezayfa´cilesdeentender
quecasualmentedescubrio´ unno-matema´tico,JohnFarey,en1928.
La idea es tomar un nu´mero natural (ej. n = 3 ) y empezar a definir la serie Farey(3) como una serie de
fraccionesquetienencomonumeradorydenominadorlosnu´merosentre1yn.EnelcasodeFarey(3)
escribiendotodasestasfraccionesser´ıan
11,12,13,21,22,23,31,32,33
Estaserietienepropiedadesmuyinteresantes,peroantesdeello.¿Podrasmostrarlasucesio´ndescritaarriba?
Entrada
Laentradaconsisteenunnu´meroentero1 n 100querepresentaelnu´meroparaelquequierescalcular
≤ ≤
Farey(n).
Salida
Lasalidaconsisteenlaseriedescritaanteriormente,laimpresio´nseradeunte´rminoporl´ınea.
Ejemplosdeentrada Ejemplosdesalida
3 9
7 1 3 -4
1 2 3 4 5 6 7 -1
10 8 9
9 8 7 6 5 4 3 2 1 -5
5 0 0
-1 -3 5 3 1

8
Arreglos multidimensionales
8.1.
Definicio´n
Paraintroducirlosarreglosmultidimensionales,definamosunvectorcomosigue:
int [] v;
Alcolocardoscorcheteshemosindicadoquesetratadelarreglodeunadimensio´n.Siescribimos
int [][] v;
dosvecesloscorcheteshemosdefinidounarreglodedosdimensiones.Losarreglosbidimensionalestambie´n
seconocecomomatrices.Definamosunarreglobidimensionalde2x3,
int [][] v= new int[2][3];
Estearreglotiene2filaspor3columnas.Paradefinirvaloresconstanteslasintaxisescomosigue:
int [][] x= {{5,2,10},{9,0,8}};
Bien ahora el resultado de System.out.println(x.length) es 2 por que tiene 2 filas. El resultado de Sys-
tem.out.println(x[0].length)esde3porquelafila0tienetreselementos.
Paraaccederaunelementoespec´ıficoserequieren2´ındices.Eldelafilayeldelacolumna.As´ıx[1][0]=9,
estoeslafila1columna0.
EnarreglosmultidimensionalesnoesposibleutilizarArrays.toString(x)paraverelarreglocomocadena.Esto
sedebeaquecadaelementodelvectoresunpunteroaotrovector.Parahacerestotenemosdosopciones:la
primerarecorrerconlainstruccio´nfor
for (int i=0; i<x.length;i++)
System.out.println(Arrays.toString(x[i]));
ylasegundautilizandolainstruccio´nforeach
for (int [] i: x)
System.out.println(Arrays.toString(i));
Los arreglos de dos dimensiones se denominan matrices. Supongamos que queremos mostrar matriz del
ejemploanteriorcomosigue:
(0,0)=5 (0,1)=2 (0,2)=10
(1,0)=9 (1,1)=0 (1,2)=8
Elco´digonosmuestraelrecorridodelvectorycomopodemosarmare´stasalida.
165

166 Cap´ıtulo8 Arreglosmultidimensionales
public class programa2
{
public static void Mat1(String [] args)
{
int [][] x= 5,2,10 , 9,0,8 ;
{{ } { }}
for ( int i=0; i<2;i++)
{
for ( int j=0; j<3;j++)
System. out . print (”(”+ i+”,”+j+”)=”+x[i ][ j]+” ”);
System. out . println ();
}
}
}
Cadavezqueterminamosdemostrarunafilabajamosimprimimosuncrylf.
8.2.
Ejercicios cl´asicos
1. Escribaunprogramaparallenardeceroslamatriztriangularsuperiordeunamatrizdedimensio´nNxN.
2. Escribaunprogramaparallenardeceroslamatriztriangularinferiordeunamatrizdedimensio´nNxN.
3. Escribaunprogramaparaimprimirunamatrizdedimensio´nNxM porfilas
4. Escribaunprogramaparaimprimirunamatrizdedimensio´nNxM porcolumnas
5. Escriba un programa para sumar dos matrices de NxM Cada valor se calcula como sigue: (c(i,j) =
a(i,j)+b(i,j)).
6. EscribaunprogramaparamultiplicardosmatricesA,B.DadosA=(a ) B =(b ) ,elproducto
ij m.n ij n.p
sedefinecomoAB =(C ) donde
ij m.p
n
c = a a
ij ir rj
r=1
X
7. Escribaunprogramaparahallarlamatriztranspuestadeunamatrizcuadradadedimensio´nMxM.
8. Escribaunprogramaparagenerarunamatrizcaracoldeunosyceros
9. Escribaunprogramaqueleaunnu´meroimpardeltecladoygenereunamatrizcuadradadondelasuma
delasfilas,columnasydiagonalesdaelmismonu´mero.Porejemploenlamatrizsiguientelasumaes
15
6 1 8
7 5 3
2 9 4
Paraejemplificarresolvamoselejerciciodelcuadradoma´gico.Eltrucoparaconstruiruncuadradode
dimensio´n impar, esto es, el nu´mero de elementos de la fila es impar, es comenzar en el medio de la
primerafila.
0 1 0
0 0 0
0 0 0

8.2 Ejercicioscla´sicos 167
Ahora avanzamos un lugar hacia arriba, en diagonal, para no salirnos del cuadrado hacemos que el
movimientoseac´ıclico.
0 1 0
0 0 0
0 0 2
Repetimoselmovimiento
0 1 0
3 0 0
0 0 2
Ahoranopodemoscontinuarendiagonal,porquelacasilladedestinoesta´ ocupada,oseaquebajamos
unfila.
0 1 0
3 0 0
4 0 2
Continuamos
0 1 6
3 5 0
4 0 2
Luegosebajaunlugar
0 1 6
3 5 7
4 0 2
Yterminaen:
8 1 6
3 5 7
4 9 2
Elprogramasiguienteconstruyeelcuadradoma´gico.
import java . util .Scanner;
public class Cuadrado
{
public static void main(String [] args)
{
Scanner lee=new Scanner(System. in );
int N = lee . nextInt ();
int [][] magico = new int [N][N];
//Comenzamos en fila 0 y al medio con 1
int fila = 0;
int col = N/2;

168 Cap´ıtulo8 Arreglosmultidimensionales
magico[ fila ][ col] = 1;
for ( int i = 2; i <= N N; i++)
∗ {
// si la diagonal es 0 recorrer un lugar
if (magico[( fila 1+N) %N][( col + 1) %N] == 0)
− {
fila = ( fila 1+N) %N;
−
col = (col + 1) %N;
}
else
{
fila = ( fila + 1) %N; // bajar una fila
}
magico[ fila ][ col] = i ;
}
// print results
for ( int i = 0; i < N; i++)
{
for ( int j = 0; j < N; j++)
{
System. out . print (magico[i ][ j] + ” t ”);
\
}
System. out . println ();
}
}
}
Enelprogramalafuncio´nmo´dulo,hacequerecorramosenformac´ıclicayaseaporfilasocolumnas.
8.3.
Dimensi´on de taman˜o variable
Hasta este momento hemos visto solo como definir arreglo donde el taman˜o es fijo. Consideremos la
definicio´nsiguiente:
int [][] v;
Estoespecificaquev esunarreglobidimensional,pero,nosehaespecificadoeltaman˜o.Elvalorinicialen
e´stecasoesnull.Conelsiguienteco´digopodemosespecificareltaman˜odelvector:
v=new int [m][n] ;
Parahacerquecadafilatengauntaman˜odiferente:Primerodefinimosunvectorsinespecificarladimensio´n
delascolumnas,soloespecificamosladimensio´ndelasfilas,digamos5:
int [][] v= new int[5][];
Luegoparacadafilaespecificamossutaman˜o:
v[0]=new int [i];

8.4 Arreglosdina´micos 169
Estonospuedeahorrarmuchoespaciodememoria.Porejemploparadefinirunamatriztriangularinferior,
cadafilaladefinir´ıamoscomosigue:
for (int i=0; i<v.length;i++)
v[0]=new int [i];
8.4.
Arreglos din´amicos
Losarreglosquepuedencambiarsutaman˜omanteniendosusvaloressedenominandina´micos.Losarreglos
ovectoresdina´micossondos:ArrayList yVector.Estasdosestructurassonsimilaresconladiferenciaque
Vector cada vez que se incrementa de taman˜o duplica su capacidad. Comienza en 10 luego duplica a 20,
despue´sa40yas´ısucesivamente.Veamosunejemplo
public class VectorDinamico
{
{
private static final String letras [] =
”a”, ”b”, ”c”, ”d”,”e”, ”f” ;
{ }
public static void main(String args [])
{
Vector<String> vector = new Vector<String >();
System. out . println (vector );
System. out . printf (” nTaman˜o: %d nCapacidad: %d n”,
\ \ \
vector . size () , vector . capacity ());
// an˜adir elementos
for (String s : letras )
vector .add(s );
System. out . println (vector );
System. out . printf (” nTaman˜o: %d nCapacidad: %d n”,
\ \ \
vector . size () , vector . capacity ());
// an˜adir ma´s elementos
for (String s : letras )
vector .add(s );
System. out . println (vector );
System. out . printf (” nTaman˜o: %d nCapacidad: %d n”,
\ \ \
vector . size () , vector . capacity ());
}
}
Elresultadodelaejecucio´nescomosigue:
[]
Tama~no: 0
Capacidad: 10

170 Cap´ıtulo8 Arreglosmultidimensionales
[a, b, c, d, e, f]
Tama~no: 6
Capacidad: 10
[a, b, c, d, e, f, a, b, c, d, e, f]
Tama~no: 12
Capacidad: 20
Antesdeinsertarvaloreselvectoresta´ vac´ıo.Seinsertan6valoresytieneunacapacidadde10.Cuandose
inserta6valoresadicionaleseltaman˜ocrecea12perolacapacidadsehaduplicadoa20.
Losme´todosdeJavaparalacoleccio´nVectorsedescribenenelcuadro
Me´todo Descripcio´n
add(Eelemento) Agregaunelementoalvector.
clear() Borralalista.
capacity() Muestraelespacioreservadoparaelvector.
addAll(inti,coleccion) Agregatodaunacoleccio´n.
addAll(inti,coleccion) Agregatodaunacoleccio´nenla
posicio´ni.
remove(inti) Quitaelelementodela
posicio´ni.
set(inti,Eelemento) Cambiaelelementodelaposicio´ni.
isEmpty() Devuelvetruesielvectorestavac´ıo.
contains(Eelemento) Devuelvetruesielvectorcontieneel
elemento.
size() Devuelveelnu´merodeelementos.
firstElement() Devuelveelprimerelemento.
lastElement() Devuelveelu´ltimoelemento.
Los ArrayList administran la memoria como una lista y crecen dina´micamente. La capacidad es igual al
taman˜o.VeamosunejemplodecomopuedecrecerunArrayListdetaman˜o.
import java . util . ArrayList ;
public class Crece
{
public static void main(String args [])
{
ArrayList v = new ArrayList (5);
for ( int i = 0; i < 10; i++)
{
v.add(i );
}
System. out . println (v);
}
}

8.4 Arreglosdina´micos 171
En este ejemplo hemos definido un vector del tipo ArrayList con taman˜o 5. Porteriormente se insertan 10
valores.Cuandosellegaall´ımitedeelementoselvectorcambiadina´micamentedetaman˜oincrementando
elmismoenuno.Cabenotarquenoesposibleaccederavaloresqueexcedeneltaman˜odelmismo.
Losme´todosdeJavaparalacoleccio´nArrayListsedescribenenelcuadro
Me´todo Descripcio´n
add(Eelemento) Agregaunelementoalvector.
clear() Borralalista.
addAll(inti,coleccion) Agregatodaunacoleccio´n.
addAll(inti,coleccion) Agregatodaunacoleccio´nenla
posicio´ni.
remove(inti) Quitaelelementodela
posicio´ni.
set(inti,Eelemento) Cambiaelelementodelaposicio´ni.
isEmpty() Devuelvetruesielvectoresta´ vac´ıo.
contains(Eelemento) Devuelvetruesielvectorcontieneel
elemento.
size() Devuelveelnu´merodeelementos.
Como ejemplo vamos a crear una lista con 5 nu´meros enteros, hacer crecer la lista, modificar y listar los
elementosdelamisma.
import java . util . ArrayList ;
public class EjemploArrayList
{
public static void main(String args [])
{
ArrayList v = new ArrayList (5);
for ( int i = 0; i < 10; i++)
{
v.add(i );
}
// imprimir los elementos
System. out . println (v);
// imprimir el elemento 5
System. out . println (v. get (5));
// cambiar el elemento 3 por 100
v. set (3, 100);
// Eliminar el elemento 5
v.remove(5);
// imprimir el taman˜o
System. out . println (v. size ());
// recorrer la lista
for ( int i = 0; i < v. size (); i++)
{
System. out . print (”Elemento ” + i
+ ”=” + v. get(i) + ” ”);
}
}

172 Cap´ıtulo8 Arreglosmultidimensionales
}
8.5.
Arreglos de m´as de dos dimensiones
Para definir arreglos de cualquier dimensio´n se ponen ma´s corchetes en c la definicio´n. Por ejemplo para
definirunarreglodetresdimensiones:
int [][][] v;
Paraaccederalosvaloresdelarreglorequeriremostres´ındices.Porejemploparadefiniruncuboconcaras
detresportres,hayqueespecificar6carasyeltaman˜odecadacara:
int [6][3][3] v;
8.6.
Ejemplo de aplicacio´n
ResolvamoselejemploBuscandoParesdeletrascuyoenunciadodice:
Juanhadecidoestudiarlasfrecuenciasdeaparicio´ndedosletrasenuntexto.Paraestodisponeunacantidad
de texto. Para entender el problema realicemos un ejemplo corto . Su pongamos que el texto es casa cosa
amor roma saca en este texto podemos los siguientes pares de letras ca, as, sa, co, os, sa, am, mo, or, ro,
om,ma,sa,ac,ca.Analizandolasfrecuenciasdecadapardeletrases:ca=2,sa=3elrestotieneunasola
aparicio´n.
Entrada
Hayvarioscasosdeprueba,cadaunoenunal´ınea.Cadal´ıneaesunacadenadelongitudarbitraria.Ytermina
cuandonohayma´sdatosenlaentrada.
Salida
La salida consiste del par de letras y la frecuencia separados por un espacio. Solo se listara´n los pares de
letras que tengan una frecuencia mayor a 3. La salida estara´ ordenada en orden alfabe´tico, primero por la
primeraletraluegoporlasegunda.Despue´sdecadacasodepruebaimprima .
−−−−−−−−−−
Elejemplodedatosdeentradaes:
casa cosa amor roma saca aca
cocacola cocacola todoas a la cola
coco coco coco coco toma cocacola
Elejemplodedatosdesalidaes:
----------
co 5
la 4
----------
co 10
oc 5
----------

8.6 Ejemplodeaplicacio´n 173
Paracontarlascombinacionesdeletrasprimerorecordamosquecadacara´cteresunnu´meroentre0y255.
Inicialmenteleemosunal´ıneacontexto=en.nextLine().trim().Usamoselme´todotrim()paraeliminar
losespaciosalfinaldelal´ınea.
Para contar los pares de caracteres definimos una matriz de 255x255. La eleccio´n del taman˜o es debido
a que existen 255 caracteres. Para contar los pares de caracteres los usamos como ´ındice. El co´digo
matriz[texto.charAt(i)][texto.charAt(i + 1)] + + incrementa en uno la ocurrencia de cada par de
caracteres.
Cuandorecorremoslamatrizel´ındicerepresentaelcaracterporestocuandoseimprimencolocamos(char)i.
ELprogramaresultantees:
import java . util .Scanner;
public class BuscaPar
{
public static void main(String [] args)
{
Scanner en =new Scanner(System. in );
int [][] matriz = new int [255][255];
String texto=””;
while (en.hasNextLine ())
{
texto=en. nextLine (). trim ();
matriz = new int [255][255];
for ( int i=0;i<texto . length() 1;i++)
−
if (texto .charAt(i)==’ ’ texto .charAt(i+1)==’ ’)
||
continue ;
else
matriz[texto .charAt(i )][ texto .charAt(i+1)]++;
for ( int i=0;i<255;i++)
for ( int j=0;j<255;j++)
if (matriz[i ][ j]>3)
System. out . println (””+(char)i+(char)j+” ”+matriz[i ][ j ]);
System. out . println(” ”);
−−−−−−−−−−
}
}
}

174 Cap´ıtulo8 Arreglosmultidimensionales
8.7.
Ejercicios
8.7.1.
JV-1322TablerodeAjedrez
UnTablerodeajedrezde8x8enlanotacio´ndeljuegodeajedrezseetiquetacomosigue:Lasfilassecuentan
de1a8,ylascolumnassonidentificadasporletrasdesdelaaalah.Unacasillasedefineconelco´digode
lacolumna yluego elde la fila,por ejemplo e4. Elcuadro siguiente muestra ladenominacio´n de todas las
casillasdelajedrez:
Usted ha decidido numerar las casillas del tablero fila por fila desde el 1 al 64. La figura muestra la
numeracio´ndelasceldas:
Porejemplolacasillaa1hasidonumeradacon1ylah8con64.
Suproblemaconsisteencambiarlanotacio´n,siesunanotacio´ndeajedrezquedescribeunacasillacambie
estanotacio´nalnumerocorrespondiente.Siesunacasillarepresentadacorrespondientecambiealanotacio´n
delajedrez.
Entrda
La entrada consiste de varios casos de prueba. La primera l´ınea contiene un nu´mero entero indicando la
cantidaddecasosdeprueba.Lassiguientesl´ıneassonloscasosdeprueba,conelnu´merodecelda,enuna
delasdosnotaciones.

8.7 Ejercicios 175
Salida
Paracadacasodepruebaescribaunalu´neaconlaidentificacio´ndelacasillaenlanotacio´nopuestaalale´ıda.
Ejemplosdeentrada Ejemplosdesalida
6 a1
1 b1
2 b4
26 3
c1 29
e4 64
h8

176 Cap´ıtulo8 Arreglosmultidimensionales
8.7.2.
JV-1323MatricesdeSumaMa´xima
Supongamosquetenemoslamatrizcuadradadefinidacomo:
2 3 -9 6
3 4 4 -5
5 5 6 3
-1 -1 -1 10
Eliminandolaprimerafilaylaprimeracolumnaobtenemoslamatriz
4 4 -5
5 6 3
-1 -1 10
Repitiendoelprocesoobtenemos
6 3
-1 10
Esteprocesoterminacuandoobtenemos unamatrizde2x2.Definimoslasumadelamatrizcomolasuma
detodossuselementos.
Entrada
La entrada consiste de varios casos de prueba, la primera l´ınea contiene el nu´mero de casos de prueba
n<1000.Paracadacasodepruebalaprimeral´ıneacontieneladimensio´ndelamatriz(m<100),seguidos
dem2elementos.
Salida
Su programa debe calcular cual de estas sub matrices tiene la suma ma´xima. La suma ma´xima debe
imprimirseenunal´ıneaporcadacasodeprueba.

8.7 Ejercicios 177
Ejemplosdeentrada Ejemplosdesalida
3 21
4 16
-2 3 -9 6 8
3 -4 4 -6
5 5 6 3
-1 -1 -1 10
2
1 4
5 6
3
-1 -1 -1
-1 2 2
-1 2 2

178 Cap´ıtulo8 Arreglosmultidimensionales
8.7.3.
JV-1324MatricesSime´tricas
Sedefineunamatrizcuadradacomosime´tricasiluegodetransponerlasfilasycolumnasobtenemoslamisma
matriz,porejemplolamatriz,siguienteessime´trica:
2 3
3 4
Entrada
La entrada consiste de varios casos de prueba, la primera l´ınea contiene el nu´mero de casos de prueba
n < 1000. Para cada caso de prueba la primera l´ınea contiene la dimensio´n de la matriz (2 m 100),
≤ ≤
seguidosdem2elementos.
Salida
Suprogramadebedeterminar,paracadacasodepruebasilamatrizessime´trica,mostrandolafraseSime´trica
oNosime´tricasegu´nseaelcaso.
Ejemplosdeentrada Ejemplosdesalida
3 Simetrica
4 No simetrica
-2 3 -9 6 No simetrica
3 -4 4 -6
-9 4 6 3
6 -6 3 6
2
1 4
5 6
3
1 2 3
1 1 4
3 4 1

8.7 Ejercicios 179
8.7.4.
JV-1327Desproporcio´nDiagonal
Se le ha encargado a usted calcular la desproporcio´n diagonal de una matriz cuadrada. La desproporcio´n
diagonaldeunamatrizcuadradaeslasumadeloselementosdesudiagonalprincipalmenoslasumadelos
elementosdeladiagonalsecundariaocolateral.
Lafiguramuestraladiagonalprincipal.
Lafiguramuestraladiagonalsecundaria.
Entrada
Laentradadedatosconsistedevarioscasosdeprueba.Elprimernu´merotieneelnu´merodecasosdeprueba.
Cadacasodepruebacomienzaconunnu´meroenteroquetieneelnu´merodefilasdelamatriz.Seguidamente
vienenN l´ıneas,conlamismacantidaddecaracteres,quecontienencaracteresentre0y9.
Salida
Lasalidaesunal´ıneaporcasodepruebaquetienediferenciadelasdosdiagonales.

180 Cap´ıtulo8 Arreglosmultidimensionales
Ejemplosdeentrada Ejemplosdesalida
4 1
3 -1
190 0
828 -24
373
4
9000
0120
0000
9000
1
6
10
7748297018
8395414567
7006199788
5446757413
2972498628
0508396790
9986085827
2386063041
5687189519
7729785238

8.7 Ejercicios 181
8.7.5.
JV-1362RotarCuadrados
Si tenemos un cuadrado de nu´meros enteros de taman˜o n, el contorno conforma un cuadrado de n*n, al
interiorexisteunsegundocontornoyas´ısucesivamente.Porejemplositenemoselarreglobidimensionalde
5*5
1 2 3 4 5
6 7 8 9 10
11 12 13 14 15
16 17 18 19 20
21 22 23 24 25
Elcontornoquellamaremosnivel0estaformadoporelcuadrado
1 2 3 4 5
6 10
11 15
16 20
21 22 23 24 25
Elcontornodenivel1eselcuadradointerior
7 8 9
12 14
17 18 19
yfinalmenteelcuadradodenivel2esta´ formadoporunsolonu´meroel13.
Rotaruncontornodenivelrsignificarotartodosloselementosunaposesio´nensentidoalasmanecillasdel
reloj.Larotacio´ndelcuadradodenivel1es:
12 7 8
17 9
18 19 14
Entrada
Laprimeral´ıneadelaentradaconsistedeunnu´meronquetieneladimensio´ndelarreglo.Luegosiguenn
l´ıneasconnvaloresenteros.Finalmentevieneunnu´merorindicandoelcuadrodequenivelrotar.
Salida
Escribaenlasalidalamatrizconelnivelsolicitadorotado.

182 Cap´ıtulo8 Arreglosmultidimensionales
Ejemplosdeentrada Ejemplosdesalida
5 1 2 3 4 5
1 2 3 4 5 6 12 7 8 10
6 7 8 9 10 11 17 13 9 15
11 12 13 14 15 16 18 19 14 20
16 17 18 19 20 21 22 23 24 25
21 22 23 24 25
1

8.7 Ejercicios 183
8.7.6.
JV-1453InvertirDiagonales
Dadaunamatrizcuadradaselepideinvertir(darvuelta)ladiagonalprincipalyladiagonalsecundaria.
Porejemplodadalamatrizde3x3:
1 2 3
4 5 6
7 8 9
Elresultadodeinvertirlasdosdiagonaleses:
9 2 7
4 5 6
3 8 1
Entrada
Laentradaconsistedevarioscasosdeprueba.Laprimeral´ıneaeselnu´merodecasosdeprueba.Cadacaso
depruebaconsistedeunal´ıneaconelnumeron 30querepresentaeltaman˜odelamatriz.Luegosiguen
≤
nl´ıneascadaunaconnnu´merosenterosseparadosporunespacio.
Salida
En la salida escriba en una l´ınea la palabra C¸aso: 2 el numero de caso de prueba. Luego escriba la matriz
resultantefilaporfila,cadanu´meroseparadoporunespacio.
Ejemplosdeentrada Ejemplosdesalida
2 Caso: 0
3 9 2 7
1 2 3 4 5 6
4 5 6 3 8 1
7 8 9 Caso: 1
4 2 2 3 5
1 2 3 4 5 7 8 8
5 6 7 8 9 7 6 6
9 8 7 6 4 4 3 1
5 4 3 2

184 Cap´ıtulo8 Arreglosmultidimensionales
8.7.7.
JV-1525MatrizFlip
La entrada consiste de matrices cuadradas y el propo´sito es conocer que transformacio´n sobre la matriz
uno, produjo la segunda matriz. Las transformaciones posibles son, flip horizontal, flip vertical o las
combinaciones.
Dadalamatriz:
1 2 3
4 5 6
 
7 8 9
 
 
Flipverticales:
7 8 9
4 5 6
 
1 2 3
 
 
Fliphorizontales:
3 2 1
6 5 4
 
9 8 7
 
 
Entrada
Losdatosconsistendemu´ltiplescasosdeprueba.Laprimeral´ıneadeuncasodepruebaconsisteeneltaman˜o
N 30delasdosmatrices.LuegosiguenN filasconN nu´merosenterosseparadosporunespacio,para
≤
laprimeramatriz.Acontinuacio´nsiguenN filasconN nu´merosenterosseparadosporunespacio,parala
segundamatriz
Laentradaterminacuandonohayma´sdatos.
Salida
En la salida escriba segu´n corresponda las transformaciones realizadas a la primera matriz para obtener la
segunda.
flipvertical
fliphorizontal
flipverticalyfliphorizontal
sintransformaciones
respuestadesconocida
”sin transformaciones”primera opcio´n ”flip horizontal”segunda opcio´n ”flip vertical”tercera opcio´n ”flip
verticalyfliphorizontalc¸uartaopcio´nrespuestadesconocida”u´ltimaopcio´n

8.7 Ejercicios 185
Ejemplosdeentrada Ejemplosdesalida
3 flip vertical
1 2 3
4 5 6
7 8 9
7 8 9
4 5 6
1 2 3

9
M´etodos, funciones, procedimientos y
clases
9.1.
Definicio´n
Volvamosalosconceptospresentadoselcap´ıtulo1cuandoseconstruyo´ elprimerprograma.
Figura 9.1 EstructuradeunprogramaJava
9.2.
Herramientas de desarrollo
Enlaimagen9.1.vemosquesehadefinidounme´todoenelinteriordeunaclase.
Enjavaunaclaseesunarchivoquetieneunnombreylainstruccio´npublicclassNombredondeelnombre
delarchivodebeigualaralnombredelaclase.Porejemplo:
public class P1 {
instrucciones de la clase
}
Sepuedendefinirdostiposdeclases:Laquepuedeejecutarseenformaindependienteylaquerequiereque
otraclaselainvoque.Paraqueunaclasepuedaejecutarseserequierequetengalainstruccio´n:
public static void main(String[] args) {
instrucciones
}
Estasinstruccionesdefinenunme´tododenominadomain.Elnombremainindicaqueesteme´todoseejecutara´
cuandoseinicieelprograma.Entrepare´ntesisesta´nlosargumentosquepuedeaceptar.Enestecasounvector
187

188 Cap´ıtulo9 Me´todos,funciones,procedimientosyclases
detipocadenaquesellamaargs.Estospara´metrossonlosquesepuedenincluirenlal´ıneadecomandoal
ejecutarelprograma.Porejemplo:
c:> java P1 los par´ametros deseados
Enestecasorecibira´unvectordetipocadenacontresvaloresargs[0]=los,args[1]=para´metros,args[2]=deseados.
Denominamosfuncionesalosme´todosquedevuelvenunresultadoovalor.
Denominamosprocedimientosalosme´todosquedevuelvenunvalor
Elme´todomainesunprocedimientoporquenodevuelveunvalor.Enjavasolonosreferimoscomome´todos.
¿Dondesepuedenescribirlosme´todos?Esposiblecodificarme´todosenelprogramaprincipal,esdecir,el
que incluye el me´todo main, o en un archivo separado. Inicialmente veamos como se trabaja en programa
principal.
public class Hola
{
// antes de un me´todo
public static void main(String [] args)
{
System. out . print (”hola ”);
}
// despues de un metodo
}
Enelejemplovemosqueseescribeantesodespue´sdeunme´todo.
9.2.1.
Sintaxisparaescribirfunciones
Paraescribirunafuncio´nsesiguelasiguientesintaxis:
tipoAdevolver NombreDeLaFunci´on (tipo NombeDelParametro, ....){
intrucciones
return valor
}
Porejemplosedeseamosrealizarunafuncio´nquenosdevuelvatruecuandounnu´meroesparyfalsecuan-
doesimpar,primeroledamosunnombreadecuado,porejemploesPar.Luegodecidimosquepara´metrosva
arecibir.Ennuestrocasodecidamosquepasaremosunnu´meroentero.Elco´digosera´ simplementeverificar
elu´ltimobitsiescerodevolvemostrueenotroscasosfalse.Conestosdatoselprogramaquedacomo:
boolean esPar(int n){
if ((n&1)==0)
return true;
else
return false;
}

9.3 Variableslocalesyglobales 189
Parautilizarlafuncio´nessuficienteconinsertarelnombredefinidocomosifueraunainstruccio´npartedel
lenguaje.Paraejemplificaresteme´todoconstruyamosunprogramaparasumartodoslosnu´merosparesentre
entreunoyquince.
public class F1
{
static boolean esPar( int n)
{
if ((n&1)==0)
return true ;
else
return false ;
}
public static void main(String [] args)
{
int suma=0;
for ( int i=0;i<16;i++)
if (esPar(i ))
suma+=i ;
System. out . println (suma);
}
}
Esnecesarioaclararqueelme´todomainesdetipostatic,porestoesnecesarioincluirlapalabrastaticantes
de la definicio´n de la funcio´n esPar. Esto significa que la direccio´n de memoria donde se cargara´ para su
ejecucio´nesfija.Nocambiadeunaejecucio´naotra.
9.2.2.
Sintaxisparaescribirprocedimientos
Paraescribirprocedimientosseguimoslosmismospasosqueparaescribirfunciones.Loquenosehacees
incluirunvaloraretornarporlosquenotieneuntipo.
void NombreDelProceimiento (tipo NombeDelOarametro, ....){
intrucciones
}
9.3.
Variables locales y globales
Las variables pueden ser globales o locales. Las variables globales son visibles en todo el programa, las
variableslocalessoloenelme´todoquesedefinio´.Veamoselsiguienteprogramaquecontieneunafuncio´n
parasumarloselementosdeunvector:
public class F2
{
static int Sumar( int [] v)
{
int suma=0;
for ( int i=0;i<v. length ; i++)
suma+=v[i ];
return suma;
}
public static void main(String [] args)
{

190 Cap´ıtulo9 Me´todos,funciones,procedimientosyclases
int suma=0;
int [] v = 1,2,3,4,5,6 ;
{ }
suma=Sumar(v);
System. out . println (suma);
}
}
Sedefinierondosvariablesconelnombresumaunaenelme´todoyotraenelprogramaprincipal.Cadauna
seconsideradiferenteylocal,porquesuvisibilidadesta´ dadasoloenelme´todoquesedefinio´.
Para ejemplificar las variables globales definiremos una variable fuera de los me´todos, esto hasta que su
visibilidad sea en todos. El programa siguiente muestra como hacer esto. Otra vez tuvimos que agregar la
palabrastatic,porqueelprogramaprincipalesdeestetipo.
public class F3
{
static int suma=0;
static void Sumar( int [] v)
{
for ( int i=0;i<v. length ; i++)
suma+=v[i ];
}
public static void main(String [] args)
{
int [] v = 1,2,3,4,5,6 ;
{ }
Sumar(v);
System. out . println (suma);
}
}
Elproblemaquetienenlasvariablesglobalessepuederesumirenlafaltadecontrol.Cualquierme´todopuede
modificarsuvalor,yestopuedellevaraerroresdif´ıcilesdedetectar.
9.4.
Definicio´n de m´etodos en archivos separados
Paradefinirme´todosenarchivosseparadosdelprogramaprincipal,primerosecreaunaclasedetipopublic
yenelinteriordelaclasecolocamoslosme´todos.Paraejemplificarestohagamosqueelme´todoparasumar
loselementosdeunvectorseaunaclaseseparada.Elprogramaquedacomosigue:
public class Suma
{
int Sumar( int [] v)
{
int suma=0;
for ( int i=0;i<v. length ; i++)
suma+=v[i ];
return suma;
}
}
Para utilizar este programa debemos crear una instancia del mismo. En esta instancia sera´n accesibles los
me´todosdefinidos.Elco´digoquedebemosescribireselsiguiente:

9.4 Definicio´ndeme´todosenarchivosseparados 191
public class P2
{
public static void main(String [] args)
{
Suma a1=new Suma();
int [] v = 1,2,3,4,5,6 ;
{ }
int suma = a1.Sumar(v);
System. out . println (suma);
}
}
En este co´digo no fue necesario especificar static. Esto debido a que la direccio´n donde se encuentran las
instruccionesejecutablessedefinio´ conlainstruccio´n:Sumaa1=newSuma().Ahorasetienelainstanciaa1
losme´todossonaccesiblesporsunombre.Enelejemploparaaccederalme´todoquesumaloselementosdel
vectorescribimosa1.Sumar(v),comoelresultadoesunenteroqueloasignamosaunavariableparaluego
mostrarenpantalla.
Para asignar valores iniciales cuando se define una clase, se debe crear un constructor. Un constructor se
definecomounme´todoquetieneelmismonombrequeelnombredelaclase.
Cambiemos el programa para hallar la suma de elementos de un vector. Creamos un constructor donde se
pasaelvector.Luegoenlosme´todosyanolepasamoselvectorporqueyalodefinimosconanterioridad.El
programaquedacomosigue:
public class vect
{
int [] v;
public vect( int [] v)
{
this .v = v;
}
int Sumar()
{
int suma=0;
for ( int i=0;i<v. length ; i++)
suma+=v[i ];
return suma;
}
}
Esnecesarioexplicarlapalabrathis.Enladefinicio´ndelconstructorunaalternativaes:
public vect(int[] v2) {
v = v2;
}
Enelejemplopusimoselmismonombrealavariabledelpara´metrov2quealavariabledelaclasev para
diferenciaracualvariablenosreferimosseutilizathis,queindicaquenosreferimosalavariabledefinidaen
laclaseynoaladelospara´metros.

192 Cap´ıtulo9 Me´todos,funciones,procedimientosyclases
Esposibledefinirmu´ltiplesconstructoresconelmismonombre,siempreycuandolospara´metrosconlosque
seinvoqueelme´todoseandiferentes.Estosellamasobrecargademe´todos.¿Cua´lconstructorseutilizara´?
Elqueigualeennombreypara´metrosenlallamadaydefinicio´ndelmismo.
9.5.
Ejemplos de aplicacio´n
Un mecanismo para contar los nu´meros primos Contando primos es el algoritmo denominado criba de
Erato´stenes.Estealgoritmosindicaqueunacribadenu´merosprimosseconstruyecomosigue:
1. Semarcanlosmu´ltiplosde2.
2. Luegolosde3,5,7,etc.sucesivamente.
3. Unavezcompletadoelmarcadolosnomarcadossonlosnu´merosprimos.
Estealgoritmoestadescritoenelcap´ıtulodenu´merosprimosconmayordetalle.Queremoscontartodoslos
nu´merosprimosentreayb.Elprogramainicialpuedeserelsiguiente:
public class P1
{
public static void main(String [] args)
{
int n = 10000000;
int [] criba = new int [n + 1];
// construccion de la criba
for ( int i = 2; i <= n; i++)
// si no se marco es numero primo
if (criba[i] == 0)
{
// marcar los multiplos de i
for ( int j = i + i ; j <= n; j = j + i)
{
criba[j] = 1;
}
}
int contar = 0, a=0, b=1000;
for ( int i = a; i <= b; i++)
{
if (criba[i]==0)
contar++;
}
System. out . println (contar );
}
}
Losobjetivosquequeremosalcanzarsonlossiguientes:
1. Escribirunaclasequepuedautilizarseenmu´ltiplesprogramas.
2. Construirme´todosparacontarlosprimos,
3. Construirme´todosparaconstruirlacriba
4. Especificareltaman˜odelacriba.

9.5 Ejemplosdeaplicacio´n 193
Estos objetivos los iremos desarrollando paso a paso. Primero creamos una clase que la denominaremos
Criba.Llevamostodoelco´digoaestaclase.
public class P2
{
public P2()
{
int n = 10000000;
int [] criba = new int [n + 1];
// construccion de la criba
for ( int i = 2; i <= n; i++)
if (criba[i] == 0)
{
for ( int j = i + i ; j <= n; j = j + i)
{
criba[j] = 1;
}
}
int contar = 0, a=0, b=1000;
for ( int i = a; i <= b; i++)
{
if (criba[i]==0)
contar++;
}
System. out . println (contar );
}
}
Parainvocaralmismoelprogramaprincipalusamoslainstruccio´n Cribaa=newCriba()
Esteprogramatieneelproblemaquesolosirveparauncasoparticular.Dividiremoselmismoenconstructor
yunme´todoparacontarquedevuelvaelnu´merodeprimos.ParahacerestoelvectorCribacambiamospara
queseaunavariableglobal,paraqueestedisponibleenlosdiferentesme´todos.
public class Criba
{
int [] criba ;
public Criba ()
{
int n = 10000000;
criba = new int [n + 1];
// construccion de la criba
for ( int i = 2; i <= n; i++)
if (criba[i] == 0)
{
for ( int j = i + i ; j <= n; j = j + i)
{
criba[j] = 1;
}
}
}
public int Contar( int a, int b)
{
int contar = 0;
for ( int i = a; i <= b; i++)
{
if (criba[i]==0)

194 Cap´ıtulo9 Me´todos,funciones,procedimientosyclases
contar++;
}
return contar ;
}
}
Adicionalmentesehanagregadodospara´metrosparaquelacuentaseaenelrangosolicitado.
Parahacerma´sentendibleelprograma,crearemosunme´todoesPrimoquedevuelvaverdaderoofalso.
public class Criba
{
int [] criba ;
public Criba ()
{
int n = 10000000;
criba = new int [n + 1];
// construccion de la criba
for ( int i = 2; i <= n; i++)
if (criba[i] == 0)
{
for ( int j = i + i ; j <= n; j = j + i)
{
criba[j] = 1;
}
}
}
public boolean esPrimo( int i)
{
if (criba[i]==0)
return true ;
else
return false ;
}
public int Contar( int a, int b)
{
int contar = 0;
for ( int i = a; i <= b; i++)
{
if (esPrimo(i ))
contar++;
}
return contar ;
}
}
Es ma´s fa´cil de entender porque no es necesario conocer la implementacio´n criba[i] == 0 para probar la
primalidad.
El programa desarrollado crea una criba de taman˜o fijo de n = 10000000 y es deseable crear una criba
variable para reducir el taman˜o de memoria utilizado y el tiempo de crear la criba. Para esto creamos un
constructor que reciba el para´metro n. Con esto tendremos dos constructores, uno cuando se especifica el
taman˜oyotroparaelvalorma´ximocuandonoseespecificaeltaman˜o:

9.5 Ejemplosdeaplicacio´n 195
public class Criba
{
int [] criba ;
public Criba ()
{
int n = 10000000;
criba = new int [n + 1];
// construccion de la criba
for ( int i = 2; i <= n; i++)
if (criba[i] == 0)
{
for ( int j = i + i ; j <= n; j = j + i)
{
criba[j] = 1;
}
}
}
public Criba( int n)
{
criba = new int [n + 1];
// construccion de la criba
for ( int i = 2; i <= n; i++)
if (criba[i] == 0)
{
for ( int j = i + i ; j <= n; j = j + i)
{
criba[j] = 1;
}
}
}
public boolean esPrimo( int i)
{
if (criba[i]==0)
return true ;
else
return false ;
}
public int Contar( int a, int b)
{
int contar = 0;
for ( int i = a; i <= b; i++)
{
if (esPrimo(i ))
contar++;
}
return contar ;
}
}
Hemos creado un nuevo problema, co´digo repetido. Ahora crearemos un me´todo crearCriba donde se
hallara´nlosvaloresyeliminara´ elco´digorepetido.
public class Criba
{

196 Cap´ıtulo9 Me´todos,funciones,procedimientosyclases
int [] criba ;
public Criba ()
{
crearCriba (10000000);
}
public Criba( int n)
{
crearCriba(n);
}
public void crearCriba( int n)
{
criba = new int [n + 1];
// construccion de la criba
for ( int i = 2; i <= n; i++)
if (criba[i] == 0)
{
for ( int j = i + i ; j <= n; j = j + i)
{
criba[j] = 1;
}
}
}
public boolean esPrimo( int i)
{
if (criba[i]==0)
return true ;
else
return false ;
}
public int Contar( int a, int b)
{
int contar = 0;
for ( int i = a; i <= b; i++)
{
if (esPrimo(i ))
contar++;
}
return contar ;
}
}
Ahoratrabajemosenelco´digodelme´todocrearCriba.Elco´digocriba[i]==0secambiaporesPrimo(i).
Luegocreamosunme´todomarcarMultiplosquemarquelosmu´ltiplosdei.Conestollegamosalaversio´n
final:
public class Criba
{
int [] criba ;
public Criba ()
{
crearCriba (10000000);
}

9.6 Cuandohayqueusarme´todosyclases 197
public Criba( int n)
{
crearCriba(n);
}
public void crearCriba( int n)
{
criba = new int [n + 1];
// construccion de la criba
for ( int i = 2; i <= n; i++)
if (esPrimo(i ))
marcarMultiplos(i );
}
public void marcarMultiplos( int i)
{
for ( int j = i + i ; j <= criba . length ; j = j + i)
{
criba[j] = 1;
}
}
public boolean esPrimo( int i)
{
if (criba[i]==0)
return true ;
else
return false ;
}
public int Contar( int a, int b)
{
int contar = 0;
for ( int i = a; i <= b; i++)
{
if (esPrimo(i ))
contar++;
}
return contar ;
}
}
9.6.
Cuando hay que usar m´etodos y clases
Esdeintere´sdividirelprogramaenme´todospara:
1. Hacerloma´sfa´cildemodificar.Cadavezqueserealizancambiosenlosprogramassehacema´sdif´ıciles
deentender.
2. Hacerloma´sfa´cildeentender.Esma´sfa´cildeentenderunpartedeunprogramaquetodoelconjunto,
estofacilitaelmantenimiento.
3. Mejorarsudisen˜o.
4. Eliminarelco´digoduplicado.Eliminarlaredundancia,lascorreccionessehacenenunsololugar.
5. Encontrarerrores.Alreorganizarunprogramasepuedenapreciartodaslassuposicionesquesehicieron.

198 Cap´ıtulo9 Me´todos,funciones,procedimientosyclases
6. Para programar ma´s ra´pido. Utilizando me´todos ya desarrollados, se desarrollara´ ma´s ra´pidamente un
nuevoprograma.
7. Distribuirunprograma.Cuandodistribuimosunprogramaparaquepuedaserincluidoenotrasaplica-
ciones,sedistribuyenlasclasesconlasinstruccionesdeuso.
Estoscambiossehacencreandome´todos,funciones,procedimientosyclases.
9.7.
Ejercicios
Codificarlossiguientesejerciciostomandoencuentatodoslosaspectosmencionadosenelcap´ıtulo.Eliminar
todoelco´digorepetido.Crearunaclasematrizqueimplementelossiguientesme´todos:
1. Crearunaclasematrizqueimplementelossiguientesme´todos:
a) Definirunamatrizbidimensional
b) Transponerlamatriz
c) Sumarconotramatrizpasadacomopara´metro.
d) Multiplicarconotramatrizpasadacomopara´metro.
e) Imprimirlamatrizresultanteporfilas
f) Copiarlamatrizaotrapasadacomopara´metro.
2. Crear una clase que permita ordenar una matriz bidimensional. Se deben implementar dos algoritmos
deordenacio´n,losme´todosaimplementarson:
a) Definirunamatrizbidimensional
b) Ordenarporlaprimeracolumna.
c) Ordenarporunacolumnaespecificada.

10
Nu´meros Primos
10.1.
Introduccio´n
Lateor´ıadelosnu´merosprimoshatenidoundesarrollomuyintensoconlasaplicacionesdecriptograf´ıa.En
estaseccio´nlededicamosunespecialintere´sdebidoalascomplejidadesquellevae´stecuandosetrabajacon
nu´merosgrandes.
10.2.
Definicio´n
Se define como primo el nu´mero entero positivo que es divisible solamente por 1 o por si mismo. Los
primerosnu´merosprimosson2,3,5,7,11,19...Comoseveelu´niconu´meroprimopareselnu´mero2.
El nu´mero 1 cumple la definicio´n sin embargo no es un nu´mero primo. Es que cada muy claro con el
teoremafundamentaldelaaritme´ticaqueindicaquetodonu´meropuederepresentarseenformau´nicacomo
elproductodeunconjuntodefactoresquesonnu´merosprimos.
Tomandounejemplo,consideremoselnu´mero20,sudescomposicio´nenfactoresprimosseria20=22 5.
∗
Ladescomposicio´n20 = 4 5noesva´lidaporque4noesunnu´meroprimo.Siconsideramoselnu´mero1
∗
comoprimosepuedeescribirmu´ltiplesdescomposicionescontodaslaspotenciasde1dadoque1elevadoa
cualquierpotenciaes1.
Elnu´mero1noespartedelosnu´merosprimos,sinembargo,algunosautoresloincluyenenciertosproblemas
espec´ıficos.
10.3.
Test de primalidad
Paramuchasaplicacionesesnecesariorealizaruntestdeprimalidadquesignificaverificarsielnu´meroes
primo o no. Esto se puede realizar por divisiones sucesivas sin embargo no es un me´todo muy adecuado
cuandosetratadenu´merosgrandes.
Esposibleprobarlaprimalidaddeunnu´meronenuntiempoproporcionalaO(√n)conelsiguienteco´digo
dedivisionessucesivas:
j = 2;
while (j * j <= n) {
if ((n%j)==0)
break; //no primo
j++;
}
Ahora escribamos un programa que cuente los nu´meros primos hasta 10,000,000 y midamos el tiempo de
proceso.
/
∗∗
Solucion al problema Contando primos
∗
199

200 Cap´ıtulo10 Nu´merosPrimos
por Divisiones Sucesivas
∗
∗
/
∗∗
import java . util .Scanner;
public class DivisionesSucesivas
{
public static void main(String [] args)
{
int contar = 0;
int n = 100000000;
for ( int i = 2; i <= n; i++)
{
if (EsPrimo(i ))
contar++;
}
System. out . println (contar );
}
static boolean EsPrimo( int numero)
{
for ( int j=2;j j <= numero; j++)
∗ {
if ((numero%j)==0)
return false ; //no primo
}
return true ; // primo
}
}
Comohabra´ podidoprobaresteprocesoesmuylentoyporlotantoesnecesariomejorarlo.Analizandolos
nu´merosprimosvemosquetodoslosnu´merosqueterminanen2,4,6,8,0sondivisiblespor2yporlotanto
nosonprimos.Comoyasabequeel2esprimosoloesnecesariorecorrerlosnu´merosimparesreduciendola
pruebaalamitaddelosnu´meros.Tambie´npodemosprobarprimeramentelosdivisiblespor3,ylosdivisibles
por5.
Elprogramacorregidoeselsiguiente:
/
∗∗
Solucion al problema Contando primos
∗
por Divisiones Sucesivas Mmejorado
∗
∗
@author Jorge Teran
∗
/
∗∗
import java . util .Scanner;
public class DivisionesSucesivasMejorado
{
public static void main(String [] args)
{
int contar = 4;
int n = 100000000;

10.4 Generacio´ndeprimos 201
Mu´ltiplode 2 3 4 5 6 7 8 9 10 11 12 13 14 15
2 x x x x x x
3 x x x x
5 x x
Marcados x x x x x x x x
Cuadro 10.1 EjemplodeunacribadeErato´stenes
for ( int i = 11; i <= n; i+=2)
{
if (EsPrimo(i ))
contar++;
}
System. out . println (contar );
}
static boolean EsPrimo( int numero)
{
if (numero%3==0)
return false ;
if (numero%5==0)
return false ;
for ( int j=7;j j <= numero; j=j+2)
∗ {
if ((numero%j)==0)
return false ; //no primo
}
return true ; // primo
}
}
10.4.
Generacio´n de primos
Elproblemaquerepresentaelme´todopresentadodedivisionessucesivaseslacantidaddedivisionesquehay
querealizar.Comoyavimoseltiempoquetomaunadivisio´nesmuchomayoraldelasuma.Paraconvertir
e´stas divisiones en suma de nu´meros, la forma ma´s fa´cil es a trave´s del me´todo denominado la criba de
Erato´stenes.
Unacribaesuntamizquepermitediscriminaralgunapropiedad,ennuestrocasolapropiedaddeprimalidad.
Erato´stenes de Ciernes invento´ este algoritmo 200 an˜os ac., y hasta ahora es uno de los algoritmos ma´s
eficienteparagenerarnu´merosprimos.
LacribadeErato´stenesseconstruyeapartirdelosmu´ltiplosdelosnu´meroscomosigue
1. Semarcanlosmu´ltiplosde2.
2. Luegolosde3,5,7,etc.sucesivamente.
3. Unavezcompletadoelmarcadolosnomarcadossonlosnu´merosprimos.

202 Cap´ıtulo10 Nu´merosPrimos
Comoseobservaenelcuadro10.1semarcanenlaprimerapasadalosmu´ltiplosde2,lasegundapasadalos
mu´ltiplosde3yas´ısucesivamente.Alterminarelproceso,losd´ıgitosnomarcadossonlosnu´merosprimos.
Codificandoesteprogramaeltiempodeprocesosereducealeliminarlasdivisiones.
/
∗∗
Solucion al problema Contando primos
∗
utilizando una criba
∗
∗
@author Jorge Teran
∗
/
∗∗
import java . util .Scanner;
public class Criba
{
public static void main(String [] args)
{
int n = 100000000;
Boolean[] criba = new Boolean[n + 1];
Criba(criba , n);
int contar = 0;
for ( int i = 2; i <= n; i++)
{
if (criba[i ]!= true )
contar++;
}
System. out . println (contar );
}
static void Criba(short [] p, int n)
{
int i = 2, j = 0, a, b;
// construccion de la criba
for (i = 2; i <= n; i++)
if (p[i] == 0)
{
for (j = i + i ; j <= n; j = j + i)
{
p[j] = true ;
}
}
}
}
Los nu´meros primos que pueden calcularse a trave´s de este me´todo se consideran nu´meros pequen˜os. El
nu´mero ma´ximo depende de la memoria de la ma´quina, la implementacio´n realizada y el lenguaje de
programacio´n. Vea que si almacena solo los nu´meros impares puede almacenar el doble de nu´meros en
lacriba.

10.5 CribadeAtkin 203
10.5.
Criba de Atkin
Conjuntamente Arthur Oliver Lonsdale Atkin conjuntamente con Daniel J. Bernstein han desarrollado
la criba de Atkin. Este trabajo se basa en la teor´ıa: cribas utilizando formas cuadra´ticas binarias, que
publicaron el an˜o 2003. Este algoritmo es ma´s complejo que la criba de Erato´stenes y puede considerarse
unaoptimizacio´ndelmismo.
Elalgoritmo no se explicara´ en e´stetexto pero sebasa en las formas cuadra´ticas 4x2 +y2 y 3x2 +y2.Se
dejaparaellectorelana´lisisdelmismo.ElprogramajavaqueusaellacribadeAtkines:
import java . util . ArrayList ;
public class Atkin
{
/
∗∗
Solucion al problema Contando primos
∗
utilizando una criba de Atkin
∗
∗
@author Jorge Teran
∗
/
∗∗
public static void main(String [] args)
{
int limite=100000000;
boolean [] esPrimo = new boolean[ limite + 1];
int sqrt = ( int )Math. sqrt ( limite );
for ( int x = 1; x <= sqrt ; x++)
for ( int y = 1; y <= sqrt ; y++)
{
int n = 4 x x + y y;
∗ ∗ ∗
if (n <= limite && (n %12 == 1 n %12 == 5))
||
esPrimo[( int )n] ˆ= true ;
n = 3 x x + y y;
∗ ∗ ∗
if (n <= limite && n %12 == 7)
esPrimo[n] ˆ= true ;
n = 3 x x y y;
∗ ∗ − ∗
if (x > y && n <= limite && n %12 == 11)
esPrimo[n] ˆ= true ;
}
for ( int n = 5; n <= sqrt ; n++)
if (esPrimo[n])
{
int s = n n;
∗
for ( int k = s; k <= limite ; k += s)

204 Cap´ıtulo10 Nu´merosPrimos
esPrimo[k] = false ;
}
int contar=2;
for ( int n = 5; n <= limite ; n+=2)
if (esPrimo[n])
contar++;
System. out . println (contar );
}
}
.
10.6.
Criba Lineal
Sehanescritoalgoritmosquesedenominanlinealesparaconstruirtodoslosnu´merosprimosmenoresaun
n.Estossellamanlinealesporquenomarcanma´sdeunavesunnu´meroparadeterminarsiesprimo.
Undelostextosma´sconocidoseseldeDavidGriesyJayadevMisrrapublicadoen1978.Posteriormentese
hanescritovariosalgoritmosquetambie´nsonlinealescomoeselcasodeJonathanP.Sorenson,Knuth,entre
otros.
Presentamosunalgoritmoqueejemplificaesto.Sinembargolasimplementacionestomanuntiempoqueno
estanpra´ctico.
import java . util .Arrays;
import java . util .Vector;
public class Pruebas
{
// criba lineal
public static void main(String [] args)
{
int N=10000000;
int lp [] = new int [N+1];
Vector<Integer> pr= new Vector<Integer >();
for ( int i = 2; i < N; i++)
{
if (lp[i]==0)
{
lp[i]=i ;
pr.add(i );
}
for ( int j=0; (j <pr. size ()) && (pr. get(j)<=lp[i])&&(i pr. get(j)<=N); j++)
∗
lp[i pr. get(j )]=pr. get(j );
∗
}
// System. out . println (pr );
// System. out . println (Arrays . toString (lp ));

10.7 AplicacionesdelaCriba 205
Hasta CantidaddePrimos
10 4
100 25
1.000 168
10.000 1.229
100.000 9.592
1.000.000 78.498
10.000.000 664.579
100.000.000 5.761.455
1.000.000.000 50.847.534
10.000.000.000 455.052.511
100.000.000.000 4.118.054.813
1.000.000.000.000 37.607.912.018
10.000.000.000.000 346.065.536.839
100.000.000.000.000 3.204.941.750.802
1.000.000.000.000.000 29.844.570.422.669
10.000.000.000.000.000 279.238.341.033.925
100.000.000.000.000.000 2.623.557.157.654.233
1.000.000.000.000.000.000 24.739.954.287.740.860
10.000.000.000.000.000.000 234.057.667.276.344.607
100.000.000.000.000.000.000 2.220.819.602.560.918.840
1.000.000.000.000.000.000.000 21.127.269.486.018.731.928
10.000.000.000.000.000.000.000 201.467.286.689.315.906.290
100,000,000,000,000,000,000,000 1,925,320,391,606,803,968,923
1,000,000,000,000,000,000,000,000 18,435,599,767,349,200,867,866
Cuadro 10.2 Cantidaddeprimosporrangoconocidosalafecha
}
}
.
Lapa´ginahttp://primes.utm.edu/proporcionaunaccesoimportantealateor´ıadenu´merosprimosypublica
lacantidaddeprimosporrangoconocidosalafecha,esta´ndetalladosenelcuadro10.2.
10.7.
Aplicaciones de la Criba
La criba no solo es u´til para generar los nu´meros primos, tambie´n con pequen˜os cambios obtener ma´s
informacio´nparaotrosprocesos.
Siqueremoscontarcuantosfactoresprimostieneunnu´meroessuficientecambiarelvectorbooleanoporun
enteroquecuenteloscualesnu´merostienencomomu´ltiploestenu´mero.ELco´digomuestraesto:
static void Criba(short [] p, int n)
{

206 Cap´ıtulo10 Nu´merosPrimos
int i = 2, j = 0, a, b;
// construccion de la criba
for (i = 2; i <= n; i++)
if (p[i] == 0)
{
for (j = i + i ; j <= n; j = j + i)
{
p[j] = ++;
}
}
}
}
Como vera´ no cuenta los factores repetidos, pero usted puede realizar algunos cambios para incluir estos
factoresencasonecesario.
Otravarianteesguardarporejemploelu´ltimofactor,estoconlafinalidadposteriordehallarlosdivisoresde
unnu´mero.Vealavarianteenelco´digosiguiente:
static void Criba(short [] p, int n)
{
int i = 2, j = 0, a, b;
// construccion de la criba
for (i = 2; i <= n; i++)
if (p[i] == 0)
{
for (j = i + i ; j <= n; j = j + i)
{
p[j] = i ;
}
}
}
}
10.8.
Factorizaci´on
Lafactorizacio´ndeunnu´meroconsisteendescomponerelmismoensusdivisores.Sedemuestraquetodos
losfactoressonnu´merosprimos.Analicequesiunodesusfactoresesunnu´merocompuestotambie´npodr´ıa
descomponerseenfactores.Paraunademostracio´nma´sformalvean[ThomasH.CormenandRivest1990].
Laformadeexpresare´stosfactoresescomosigue:an1an2an3....Losfactoresprimosde168son2,2,2,3,7
1 2 3
queseexpresacomo23 3 7 = 168.Elsiguienteco´digomuestraelprocesodefactorizacio´ndenu´meros.
· ·
Hayqueindicarqueesteprocesoesaplicableanu´merospequen˜os.
/
∗∗
Calcula los factores primos de N
∗
/
∗∗
public class Factores
{
public static void main(String [] args)
{
long N = Long.parseLong(args [0]);

10.9 Pruebadelaprimalidad 207
// long N = 168;
System. out
. print (”Los factores primos de: ”
+ N + ” son: ”);
for (long i = 2; i <= N / i ; i++)
{
while (N % i == 0)
{
System. out . print (i + ” ”);
N = N / i ;
}
}
// Si el primer factor ocurre una sola vez
if (N > 1)
System. out . println (N);
else
System. out . println ();
}
}
Utilizandolavariantequesedesarrollo´ parahallarelu´ltimofactorpodemosmejorareltiempodeprocesode
lafactorizacio´ndividiendosoloentrelosquesonfactoresdelnu´mero.Elco´digoescomosigue:
// n numero a factorizar
while(n>0)
{
if (criba[n]==n)
{
System. out . println (n);
break;
// es primo
}
else
{
System. out . println (n);
n=n/ criba[n];
}
}
10.9.
Prueba de la primalidad
Lapruebadeprimalidadessimpleparanu´merosprimospequen˜os.Sepuedehacerpordivisionessucesivas,
au´ncuando,esmejorutilizarunacribaconnu´merosprecalculados.Lasdificultadesenelca´lculodenu´meros
primos radica cuando los nu´meros a tratar son grandes. Esto hace necesario buscar otros me´todos para
determinar la primalidad de los mismos. Analizamos algunos me´todos sin ahondar en las demostraciones
queesta´nampliamentedesarrolladasenlateor´ıadenu´merosyela´readecriptograf´ıa.

208 Cap´ıtulo10 Nu´merosPrimos
10.10.
Teorema de Fermat
Esteteoremaindicaquetodonu´meroprimocumplelarelacio´n:
an−1 1 m´od n a n (10.10.1)
≡ ∀ ≤
porloqueparecesuficienterealizaresteca´lculoparadeterminarlaprimalidad.
Desafortunadamente solo sirve para conocer si un nu´mero es compuesto dado que para algunos nu´meros
primosnosecumple.Estosnu´merossedenominannu´merosdeCarmichael.Veamosporejemploelnu´mero
compuesto561:
2561−1
m´od 561=1
Algunosnu´merosquenocumplenesteteoremasonel561,1105,1729.Estosnu´merossedenominanpseudo
primos.
Paradeterminarsiunnu´meroescompuestopodemoscomenzarunalgoritmocona = 2yelmomentoque
nosecumplaelteoremapodemosdecirqueelnu´meroescompuesto.Enotroscasosseindicaqueelnu´mero
esprobablementeprimo.
Lautilidaddeesteme´todoseveeneltratamientodenu´merosgrandesdondelafacilidaddelaexponenciacio´n
mo´duloesmuchoma´seficientequeladivisio´n.
10.11.
Prueba de Miller - Rabin
Este algoritmo tiene su nombre por los autores del mismo. Esta prueba provee un algoritmo probab´ılistico
eficienteaprovechandoalgunascaracter´ısticasdelascongruencias.
Dadounenteronimpar,hagamos n = 2rs+1consimpar.Escogemos unnu´meroenteroaleatoriamente
y sea e´ste 1 a n. Si as 1 m´od (n) o a2js 1 m´od (n) para algu´n j, que este´ en el rango
≤ ≤ ≡ ≡ −
0 j r 1,sedicequenpasalaprueba.Unnu´meroprimopasalapruebaparatodoa.
≤ ≤ −
Para utilizar este concepto se escoge un nu´mero aleatorio a. Si pasa la prueba, probamos con otro nu´mero
aleatorio.Sinopasalapruebadecimosqueelnu´meroescompuesto.Sehaprobadoquelaprobabilidadde
que,unnu´meroapaselaprueba,esde 1 porloquehayquerealizarvariaspruebasparatenerma´scerteza.
4
El propo´sito de comentar este algoritmo es el hecho que la implementacio´n de Java ya lo incluye en sus
me´todosparatrabajarconnu´merosgrandesporloque,nodesarrollaremoselalgoritmoenextenso.
Conlafinalidaddecompararconlosotrosalgoritmosseincluyeelprograma.
/
∗∗
Ejemplo de una implementacio´n de algoritmo
∗
de Miller Rabin
∗ −
∗
@author Jorge Teran
∗
/
∗∗
import java . util .Scanner;
public class MillerRabin
{
public static int n = 100000000;

10.11 PruebadeMiller-Rabin 209
public static void main(String [] args)
{
int contar = 0;
for ( int i = 2; i <= n; i++)
if (Miller Rabin(i) == true )
contar++;
System. out . println (contar );
}
public static boolean Miller Rabin( int n)
{
if (n <= 1)
return false ;
else if (n == 2)
return true ;
else if ( iteracion Miller Rabin (2, n)
&& (n <= 7 iteracion Miller Rabin (7, n))
||
&& (n <= 61 iteracion Miller Rabin (61, n)))
||
return true ;
else
return false ;
}
private static boolean iteracion Miller Rabin ( int a, int n)
{
int d = n 1;
−
int s = Integer . numberOfTrailingZeros(d);
d >>= s;
int a elevado a = exponente modulo(a, d, n);
if (a elevado a == 1)
return true ;
for ( int i = 0; i < s 1; i++)
− {
if (a elevado a == n 1)
−
return true ;
a elevado a = exponente modulo(a elevado a , 2, n);
}
if (a elevado a == n 1)
−
return true ;
return false ;
}
private static int exponente modulo( int base , int potencia , int modulo)
{
long resultado = 1;
for ( int i = 31; i >= 0; i )
−− {
resultado = ( resultado resultado ) %modulo;
∗
if (( potencia & (1 << i )) != 0)
{

210 Cap´ıtulo10 Nu´merosPrimos
resultado = ( resultado base) %modulo;
∗
}
}
return ( int ) resultado ;
}
}
10.12.
Nu´meros Grandes
Laaritme´ticadenu´merosgrandesesesencialenvarioscampostalescomolacriptograf´ıa.Lasbibliotecasde
Javaincluyenunavariedaddefuncionesparaeltratamientodee´stosnu´meros.Cabehacernotarquecuando
setrataconnu´merospequen˜osestaslibrer´ıassonma´slentasquelosme´todosdescritosconanterioridad.
Constructores
BigInteger(Stringval) Permiteconstruirunnu´merograndeapartirdeunacadena
BigInteger(intlargo,intcerteza,Randomr) Permiteconstruir
un nu´mero probablemente primo de la longitud de bits especificada, la certeza especificada y
randomesungeneradordenu´merosaleatorios.
Me´todos
add(BigIntegerval) Devuelvethis+val
compareTo(BigIntegerval) Comparathisconvalydevuelve
1,0,1paraloscasosquesean<,=,>respectivamente
−
intValue() Devuelveelvalorenterodethis
gcd(BigIntegerval) Hallaelma´ximocomu´ndivisorentrethisyval
isProbablePrime(intcerteza) .-Pruebasielnu´meroesprobablementeprimoconelgradodecerteza
especificado.Devuelvefalsosielnu´meroescompuesto.
mod(BigIntegerm) Devuelveelvalorthis m´od m
modInverse(BigIntegerm) Retornaelvalor
this−1 m´od m
modPow(BigIntegerexponente,BigIntegerm) Devuelve
thisexponente m´od m
multiply(BigIntegerval) Devuelvethis val
∗
pow(intexponente) Devuelvethisexponente
probablePrime(intlongitud,Randomrnd) Devuelve un nu´mero probablemente primo. El grado de
certezaes100.Yrndesungeneradordenu´merosaleatorios.
remainder(BigIntegerval) Devuelvethis%val
subtract(BigIntegerval) Devuelvethis val
−
toString(intradix) Devuelveunacadenaenlabaseespecificada.

10.12 Nu´merosGrandes 211
10.12.1.
Ejemplo
Hallar un nu´mero primo aleatorio de 512 Bits. La funcio´n probablePrime utiliza para e´sto las pruebas de
Miller-RabinyLucas-Lehmer.
/
∗∗
Programa para hallar un numero
∗
probable primo de 512 bits
∗
@author Jorge Teran
∗
∗
/
∗
import java .math. BigInteger ;
import java . util .Random;
public class PrimoGrande
{
public static void main(String args [])
{
Random rnd = new Random(0);
// generar un probable primo de 512 bits
// con una probabilidad de que sea compuesto
// de 1 en 2 elevado a l00 .
BigInteger prime =
BigInteger . probablePrime(512, rnd );
System. out . println (prime );
}
}
Unejemplodeejecucio´ndelprogramaes:
11768683740856488545342184179370880934722814668913767795511
29768394354858651998578795085800129797731017311099676317309
3591148833987835653326488053279071057
Veamos otroejemplo. Supongamos que queremos desarrollar elalgoritmode encriptacio´n de llavepu´blica
RSA . El algoritmo consiste en hallar dos nu´meros d,e que cumplan la propiedades siguientes: c =
memodnym=cdmodn.Pararesolverestoprocedemoscomosigue:
1. Escogerdosnu´merosprimospyqconp=q
6
BigInteger p = new BigInteger(longitud/2, 100, r);
BigInteger q = new BigInteger(longitud/2, 100, r);
2. Calcularn=pq
n = p.multiply(q);
3. Escogerequesearelativameteprimoa(p-1)(q-1)

212 Cap´ıtulo10 Nu´merosPrimos
BigInteger m = (p.subtract(BigInteger.ONE))
.multiply(q.subtract(BigInteger.ONE));
e = new BigInteger("3");
while(m.gcd(e).intValue() > 1)
e = e.add(new BigInteger("2"));
4. Calcularelmultiplicativoinversodee
d = e.modInverse(m);
5. Publicarlaclavepu´blicacomoelparp=(e,n)
6. Publicarlaclaveprivadacomoelpars=(d,n)
Veamos el co´digo completo. Aqu´ı hay que hacer notar que en Java existen dos clases para hallar nu´meros
aleatoreos,RandomySecureRandom.Ladiferenciaentreambasesta´ enquelaclaseSecureRandomhacela
semilla inicial de generacio´n de nu´meros menos predecibles. Esto significa que de una ejecucio´n a otra la
secuenciaaleatorianovaaserlamisma.
/
∗∗
Programa para probar el cifrado
∗
de clave publica
∗
@author Jorge Teran
∗
@param args ninguno
∗
/
∗
import java .math. BigInteger ;
import java . security .SecureRandom;
class Rsa
{
private BigInteger n, d, e;
public Rsa( int longitud)
{
SecureRandom r = new SecureRandom();
BigInteger p = new BigInteger(longitud /2 , 100, r );
BigInteger q = new BigInteger(longitud /2 , 100, r );
n = p. multiply(q);
BigInteger m = (p. subtract (BigInteger .ONE))
. multiply(q. subtract (BigInteger .ONE));
e = new BigInteger (”3”);
while(m.gcd(e). intValue () > 1)
e = e.add(new BigInteger (”2”));
d = e.modInverse(m);
}
public BigInteger cifrar (BigInteger mensaje)
{
return mensaje.modPow(e, n);
}

10.13 LecturasparaProfundizar 213
public BigInteger decifrar (BigInteger mensaje)
{
return mensaje.modPow(d, n);
}
public static void main(String [] args)
{
Rsa a = new Rsa (100); // Hallar d y e de 100 Bits
BigInteger mensaje=new BigInteger(”64656667686970”);
BigInteger cifrado= a. cifrar (mensaje );
BigInteger limpio= a. decifrar ( cifrado );
System. out . println (mensaje );
System. out . println ( cifrado );
System. out . println (limpio );
}
}
10.13.
Lecturas para Profundizar
Para profundizar el tratamiento de los nu´meros primos se puede leer Factorization and Primality Testing
[Bressoud 1988], Primes and Programming [Giblin 1993], y un texto con muchas curiosidades Prime
Numbers-TheMostMysteriousFiguresinMath[Wells2005].
Enla(http://mathworld.wolfram.com/search/)enciclopediadematema´ticasMathworldsepuedenencontrar
otras pruebas de primalidad tanto probabil´ısticas, como determin´ısticas de las que mencionamos: Curva
el´ıptica, test de primalidad de Adleman-Pomerance-Rumely, AKS de Agragual, Lucas-Lehmer, Ward’s y
otros.
Muchosdee´stosme´todosnosehanvistoefectivosparalapruebadeprimalidadcuandosetratadenu´meros
grandes.
10.14.
Ejemplos de aplicacio´n
Algunos problemas se pueden resolver directamente con los algoritmos mostrados, sin embargo, otros
requieren una te´cnica un poco diferente. En algunos casos es mejor construir los posibles resultados que
probartodoslosnu´meros.
Analicemoselproblemadenominadoprimosredondos.Esteproblemasedescribeenlapartedeejercicios.
La definicio´n indica que un nu´mero primo es redondos cuando al quitar sucesivamente los d´ıgitos de
derecha a izquierda los resultados que obtenemos tambie´n son nu´meros primos. Por ejemplo del nu´mero
719,quitamosel9ytenemos71queesprimo.Luegoquitamosel1obteniendo7quetambie´nesprimo.
Para resolver este problema tenemos algunas dificultades, primero que se pide que se evalu´en todos los
nu´meroshasta1010yennuestracribadeEratostenessolosepuedeevaluarhasta107.
Enestecasoutilizaremoslate´cnicadeconstruirlosnu´merosquesepiden,enlugarde,partirdeunnu´mero
primoyverificarsicumplelapropiedadpedida.
Los nu´meros primos terminan en 1,3,7,9 excepto el nu´mero 2. Con esta propiedad podemos generar
nu´merosdelasiguienteforma:

214 Cap´ıtulo10 Nu´merosPrimos
Inicialmente comenzamos con los primos de un d´ıgito. Tomamos el nu´mero 2 y agregamos las posibles
terminaciones, para obtener 21,23,27,29. Verificamos para el primer valor si es primo o no lo es. En este
casoel23esprimo,porlotantorepetimoselprocesoparaobtener231,233,237,239.Verificamoscadauno
deellosparasabersiesprimo,encuyocasorepetimoselprocesoparalosqueseanprimos.
Posteriormenteseguimosconlosnu´mero2,3,5,7,9hastaterminardeprocesartodoslosnu´meros.
/
∗∗
Solucion al problema numeros redondos
∗
son los que truncando el ultimo digito tambien
∗
son primos
∗
@author Jorge Teran
∗
/
∗∗
import java . util .Scanner;
public class NumerosRedondos
{
static boolean esPrimo(long p)
{
// System. out . println (p);
for( int i =2;(long )( i i)<=p; i++)
∗
if (p%i==0)
return false ;
return true ;
}
public static int n = 1000;
public static long [] p = new long[n + 1];
public static void main(String [] args)
{
int i = 2, j = 0, k=0,a=0, b=0,a1 ,b1, contar ;
// generar los posibles numeros pimos Terminan
// en 1,3,7,9
// los primos de un digito el uno fue incluido por def .
p[0]=1;
p[1]=3;
p[2]=7;
p[3]=9;
p[4]=2;
a=0; b=4; contar=4;
for (i=0;i<9;i++)
{
for(j=a;j<=b; j++)
{
for (k=0;k<4;k++)
{
if (esPrimo(p[j] 10+p[k]))
∗ {
contar++;
p[contar]=p[j] 10+p[k];
∗
}

10.14 Ejemplosdeaplicacio´n 215
}
}
a=b+1;
b=contar ;
// System. out . println (a+” ”+b);
}
System. out . println (p[contar ]);
contar=0;
for (long z : p)
if (z>0)
{
// System. out . print (z+” ”);
contar++;
}
System. out . println (contar );
}
}
Analicemosotroejercicio,estavezveamoselejerciciocasiprimosdescritosenlaseccio´ndeejercicios.
Unnu´merosedenominacasiprimosinoesprimoytieneunsolofactor.Unaprimeraaproximacio´npuede
sertomartodoslosnu´merosnoprimosyhallarsusfactores.Contamoscuantosfactoressetienenysiesuno
hacemoslacuenta.Conestealgoritmoencontramosunasolucio´nmuylentaparalosvaloresextremos.
/
∗∗
Solucion lenta al problema CasiPrimo
∗
∗
/
∗∗
import java . util .Scanner;
public class CasiPrimoSlow
{
public static int n = 10000000;
public static int [] p = new int [n + 1];
public static void main(String [] args)
{
int contar = 0;
int i = 2, j = 0, a, b;
// construccion de la criba
for (i = 2; i i <= n; i = i + 1)
∗
// funciona en criba
if (p[i] == 0)
{
for (j = i + i ; j <= n; j = j + i)
{
p[j] = 1;
}
}
Scanner in = new Scanner(System. in );

216 Cap´ıtulo10 Nu´merosPrimos
while (in .hasNext ())
{
a = in . nextInt ();
b = in . nextInt ();
contar = 0;
for (i = a; i <= b; i++)
{
if (p[i] != 0)
{
if (Factores(i ))
{
contar++;
}
}
}
System. out . println (contar );
}
}
static boolean Factores( int N)
{
int s = 0;
for ( int i = 2; i <= N / i ; i++)
{
if (p[i] == 0)
{
if (N % i == 0)
{
s++;
}
while (N % i == 0)
{
N = N / i ;
}
}
}
if (N != 1)
{
s ++;
}
return (s<2);
}
}
Para resolver este ejercicio eficientemente recurriremos a una modificacio´n en la criba de Eratostenes.
Recordemosqueloquehacemosesmarcarlosnu´meroscompuestos.Cadavezquemarcamosunnu´meroes
porque este tiene un factor, entonces cambiemos la lo´gica. Sumemos 1 en lugar de colocar en 1. Ahora la
cribaalmacenaelnu´merodefactores,conloquelacuentasehacetrivial.Elco´digomuestralasolucio´n.
/
∗∗
Solucion final al problema Casi primos
∗
∗
/
∗∗
import java . util .Scanner;

10.14 Ejemplosdeaplicacio´n 217
public class CasiPrimo
{
public static int n = 10000000;
public static int [] p = new int [n + 1];
public static void main(String [] args)
{
int contar = 0;
int i = 2, j = 0, a, b;
// construccion de la criba
for (i = 2; i <= n; i++)
if (p[i] == 0)
{
for (j = i + i ; j <= n; j = j + i)
{
p[j] ++;
}
}
Scanner in = new Scanner(System. in );
while (in .hasNext ())
{
contar = 0;
a = in . nextInt ();
b = in . nextInt ();
for (i = a; i <= b; i++)
{
if (p[i] == 1)
{
contar++;
}
}
System. out . println (contar );
}
}
}
Comoveunapequen˜avariacio´nalacribapuedeproporcionarresultadosadicionalesmuyinteresantes.

218 Cap´ıtulo10 Nu´merosPrimos
10.15.
Ejercicios
10.15.1.
JV-1033:ContandoPrimos
Los nu´meros primos son aquellos que son solo divisibles por si mismo o el uno. La lista de los primeros
nu´merosprimoses2,3,5,7,9,11,13,17,19
Dados0 a,b 107 contarcuantosprimoshayeneserango.
≤ ≤
Entrada
La entrada consiste de varios casos de prueba. La primera l´ınea contiene el nu´mero de casos de prueba.
Lasl´ıneassiguientescorrespondenaloscasosdeprueba,cadacasodepruebacontienedosenterosa,b,La
entradaterminacuandonohayma´sdatos.
Salida
Paracadacasodepruebasuprogramadebemostrar,enlasalida,unal´ıneaconelnu´merodeprimosexistente
entreaybinclusive.
Ejemplosdeentrada Ejemplosdesalida
4 168
2 1000 68906
100000 1000000 586081
1000000 10000000 664579
2 10000000

10.15 Ejercicios 219
10.15.2.
JV-1080:Ra´ızdigitalPrima
La ra´ız digital de un nu´mero se halla adicionando todos lo d´ıgitos en un nu´mero. Si el nu´mero resultante
tienema´sdeund´ıgito,elprocesoesrepetidohastatenerund´ıgito.
Tu trabajo en este problema es calcular una variacio´n de la ra´ız digital? una ra´ız digital prima. El proceso
deadicio´ndescritoarribaparacuandosoloquedaund´ıgito,peropodemospararenelnu´merooriginal,oen
cualquiernu´merointermedio(formadoporlaadicio´n)queseanu´meroprimo.
Sielprocesocontinu´ayelresultadoesund´ıgitoquenoesprimo,entonceselnu´merooriginalnotienera´ız
digitalprima.
Un entero mayor que uno es llamado nu´mero primo si tiene solo dos divisores, el uno y si mismo. Por
ejemplo:
Losprimerosseisprimosson2,3,5,7,11,y13.
Elnu´mero6tienecuatrodivisores:6,3,2,y1.Poreso6noesprimo.
Advertencia:ennu´mero1noesprimo.
Ejemplos:
1Estenoesunnu´meroprimo,as´ıque1notienera´ızdigitalprima.
3Esteesunnu´meroprimo,as´ıquelara´ızdigitalprimade3es3.
4Estenoesunnu´meroprimo,as´ıque4notienera´ızdigitalprima.
11Esteesunnu´meroprimo,as´ıquelara´ızdigitalprimade11es11.
642Estenoesunnu´meroprimo,as´ıquesumando6+4+2=12.Estenoesunnu´meroprimo,as´ıque
sumando1+2=3.Estesiesunnu´meroprimo,as´ıquelara´ızdigitalprimade642es3.128Esteno
esunnu´meroprimo,as´ıquesumando1+2+8=11.Esteesunnu´meroprimo,as´ıquelara´ızdigital
primade128es11.
886Estenoesunnu´meroprimo,as´ıquesumando8+8+6=22.Estenoesunnu´meroprimo,as´ıque
sumando2+2=4.Estenoesunnu´meroprimo,as´ıque886notienera´ızdigitalprima.
Entrada
Laprimeral´ıneade laentrada contendra´ elnu´mero decasos de prueba. Cada casode prueba viene en una
l´ıneaycontendra´ unenteroencadal´ıneaenelrangode0a999999inclusive.
Salida
Sielnu´meroingresadotienera´ızdigitalprima,entoncessedebedesplegarelvalororiginalyelvalordela
ra´ızdigitalprima,casocontrariosedespliegaelvalororiginalseguidoporlapalabranone,losvaloresdeben
estaralineadosconunajustificacio´nderechade7espacios,comosemuestraenelejemplodesalida.

220 Cap´ıtulo10 Nu´merosPrimos
Ejemplosdeentrada Ejemplosdesalida
5 134 none
134 11 11
11 642567 3
642567 912367 912367
912367 9234567 none
9234567

10.15 Ejercicios 221
10.15.3.
JV-1301:Nu´merosFeos
Losnu´merosfeossonnu´meroscuyosu´nicosfactoresprimosson2,3,o5.
Lasecuencia:
1,2,3,4,5,6,8,9,10,12,15,....
Muestralosprimeros11nu´merosfeos.Porconvencio´nseincluyeel1.
Estoequivaleaencontrarlosnu´merosquesepuedenformarpor2a3b5c.Escribaunprogramaqueencuentre
eimprimaelnu´mero1500.
Entrada
Noexistendatosdeentradaenesteproblema.
Salida
Lasalidadebeconsistirdeunal´ıneareemplazandonu´meroconelnu´merocalculado.
Ejemplos de entrada
No existen datos de entrada en este problema.
Ejemplos de salida
El numero feo 1500 es ......

222 Cap´ıtulo10 Nu´merosPrimos
10.15.4.
JV-1366:FactorizarunNu´meroGrande
Setieneunnu´merocompuesto2 n 231.Hallarsusfactoresprimos.Comoejemplolosfactoresprimos
≤ ≤
de36son2,2,3,3.
Sielnu´meroesprimoporejemploelnu´mero7seimprimira´ unsolofactorel7.
Entrada
Laentradaconsistedevarioscasosdeprueba.Encadal´ıneasetieneunnu´meroenteropositivocompuesto.
Laentradaterminacuandonohayma´sdatos.
Salida
Paracadacasodepruebaescribalosfactoresprimosdelnu´meroenunasolal´ıneaseparadosporunespacio.
Ejemplosdeentrada Ejemplosdesalida
36 2 2 3 3
1504703107 1504703107
600851475143 71 839 1471 6857
60085147514356 2 2 83 179 683 1480319
9223372036854775805 5 23 53301701 1504703107
9223372036854775807 7 7 73 127 337 92737 649657

10.15 Ejercicios 223
10.15.5.
JV-1337:PrimosRedondos
El nu´mero n = 719 tiene una propiedad muy interesante. Siendo n un nu´mero primo es posible quitar
continuamentesusd´ıgitosdederechaaizquierdaenformacontinuaycadaunodelosnu´merosremanentes
tambie´nesprimo.Encadaetapa:719,71,y7tambie´nsonnu´merosprimos.
Tomeencuentaquelosnu´meros1,2,3,5yel7seconsideranredondos.Notequeelnu´mero1noesprimo,
peroenesteejercicioseloconsiderarcomotal.Porestemotivoel11seconsideraunnu´meroredondo.
Eltiempodeprocesoparaesteprogramaesde1segundo.
Pararesolverelproblemaenuntiempoadecuadotomeencuentaquelosnu´merosprimosterminanen1,3,7
y9.Conestaideaconstruyatodoslosnu´merosquecumplanladefinicio´ndada.
Entrada
Nohaydatosdeentrada
Salida
Suprogramadecontarcuantonu´merosprimosredondosexistenentre1y1010
Ejemplosdeentrada Ejemplosdesalida
140

224 Cap´ıtulo10 Nu´merosPrimos
10.15.6.
JV-1347:ParesdeRuth-Aaron
Este nombre fue dado por Carl Pomerance en honor a Babe Ruth y Hank Aron estrellas de las ligas del
baisballlestadounidense.Elre´cordqueten´ıaRutherade714entradas,quesuperadaporAronel8deabril
de 1974, con un total de 715 entradas. Uno de los estudiantes de Pomerance advirtio´ que la suma de los
factoresprimosde714y715eraniguales.Veamos:
Sifactorizamosambosnu´merosobtenemoslassiguientesdescomposiciones:
714=2 3 7 17
× × ×
715=5 11 13
× ×
Sinosfijamosenlassumasdeambasfactorizacionestenemosque:
2+3+7+17=5+11+13=29
A los nu´meros que satisfacen esta propiedad, es decir, a los pares consecutivos cuya descomposicio´n
en factores primos tienen la misma suma, Pomerance les llamo´ pares de Ruth-Aaron. Y claro esta´, los
ordenadores son fanta´sticos. Pomerance descubrio´ que entre los nu´meros menores a 20,000 hay 26 pares
deRuth-Aaron.Elmayorene´sterangoloformanel18,490yel18,491.
Si solo consideramos los factores primos diferentes los primeros pares de Ruth-Aaron son: (5,6), (24,25),
(49,50),(77,78),(104,105),(153,154),(369,370),(492,493),(714,715),(1682,1683)y(2107,2108)
Sicontamoslosfactoresprimosrepetidos,porejemplo8=2 2 2y9=3 3con2+2+2+=3+3
× × ×
los primeros pares de Ruth-Aaron son: (5,6), (8,9), (15,16), (77,78), (125,126), (714,715), (948,949) y
(1330,1331).
Lainterseccio´ndelasdoslistases:(5,6),(77,78),(714,715).
Entrada
Laentradaconsistedevarioscasosdeprueba.Laprimeral´ıneadeuncasodepruebacontieneunenteroN
representandoelnu´merodecasosdeprueba(1 N 100).Enlassiguientesl´ıneasdecadacasodeprueba
≤ ≤
contienendosenterosa,b(2 a,b 1000000),
≤ ≤
Salida
Para cada caso de prueba su programa debe mostrar en la salida los pares de Ruth-Aron, entre a y b, que
pertenecen a la interseccio´n de ambas listas, la que incluye factores primos repetidos y la que no incluye
factoresprimosrepetidos.
Ejemplosdeentrada Ejemplosdesalida
1 5 6
2 1331 77 78
714 715

10.15 Ejercicios 225
10.15.7.
JV-1636:CasiPrimos
Los nu´meros casi primos son nu´meros no-primos que son divisibles por solo un nu´mero primo. En este
problema tu trabajo es escribir un programa que encuentre la cantidad de nu´meros casi primos dentro de
ciertorango.
Noseconsiderancasiprimoslosnu´merosprimos.
Veamosunejemplo,sitomamoselrangoentre2y10solohay3nu´merosCasiprimos:
El4solodivisibleporel2,porloqueescasiprimo
El6esdivisiblepor2y3,porloquenoescasiprimo
El8solodivisibleporel2,porloqueescasiprimo
El9solodivisibleporel3,porloqueescasiprimo
El10esdivisiblepor2y5,porloquenoescasiprimo
Losnu´meros2,3,5,7nosoncasiprimosonprimos.
Entrada
Laprimeral´ıneadelaentradacontieneunenteroN (N 600)queindicacuantosconjuntosdedatossiguen.
≤
CadaunadelassiguientesN l´ıneassonlosconjuntosdeentrada.Cadaconjuntocontienedosnu´meroenteros
lowyhigh(0 low high 107).
≤ ≤ ≤
Salida
Porcadal´ıneadeentradaexceptolaprimerausteddebeproducirunal´ıneadesalida.Estal´ıneacontendra´un
entero,queindicacuantosnu´meroscasiprimoshaydentrodelrango(incluyendo)low...high.
Ejemplosdeentrada Ejemplosdesalida
6 3
2 10 1
10 20 10
2 100 236
2 1000000 241
500000 5000000 555
2 10000000

11
Nu´meros de Fibonacci
11.1.
Introduccio´n
Fibonaccifueunodellosma´sreconocidosmatema´ticosdelaedadmedia.SunombrecompletofueLeonardo
de Pisa. Nacio´ en Pisa, Italia, un importante pueblo comercial en esa e´poca en 1175. Su padre se llamaba
GuglielmoBonacci,ycomoseutilizabafiparadecirhijode,quedoelnombredeFibonacci.
Leonardoviajo´ extensivamenteporlacostadelmediterra´neodondeaprendio´ laformaenlaqueloscomer-
cianteshindu´esya´rabesutilizabanlaaritme´tica.Popularizo´ losconocimientosdelosa´rabesintroduciendo
losnu´merosara´bicosalmundooccidental.
Lasucesio´n1,1,2,3,5,8....lohizofamosoyllevasunombre.
Estasucesio´nsearmasumandolosdosnu´merosanteriores,paraobtenerelsiguientenu´mero.Matema´tica-
mentef
n
=f n−1+f n−2.Estasecuacionessedenominanecuacionesrecurrentesoderecurrencia.
11.2.
Programando la secuencia
Para hallar esta secuencia inicialmente la programafmos utilizando la fo´rmula, sumar un valor con los
dos anteriores, Primero mostramos el primer valor de la serie, luego iteramos hasta hallar los valores que
deseamos.Elprogramaresultante:
import java . util . ;
∗
public class Fib
{
public static void main(String [] args)
{
int y=1;
int n=0;
int x=0;
int fib=0;
while (n<6)
{
fib=x+y;
System. out . print ( fib+ ” ”);
x=y;
y=fib ;
n++;
}
}
}
227

228 Cap´ıtulo11 Nu´merosdeFibonacci
Comohallarlasolucio´ndelaecuacio´nf n = f n−1+f n−2 puedeveren[Pommier1993].Noesintencio´n
deestetextotrabajarenmatema´ticadiscreta,porloquesolopresentamoslasolucio´n:
1 1+√5 1 √5
f(n)= [( )n ( − )n]
√5 2 − 2
Elprograma
import java . util . ;
∗
public class Fib2
{
public static void main(String [] args)
{
double n=6;
double r5 = Math. sqrt (5.0);
double fib = (Math.pow((1+r5)/2 ,n) Math.pow((1 r5)/2 ,n))/ r5;
− −
System. out . println ( fib );
}
}
Resuelve el problema de hallar la secuencia, claro esta´, que con un error de precisio´n. Para el ejemplo del
programaelFibonacci6da8,000000000000002.
Sidividimoslosvaloresconsecutivosdelaserie,cadaunoconelelementoanterior,obtenemos
1/1 1
2/1 2
3/2 1.5
5/3 1.66
8/5 1.6
13/8 1.625
21/13 1.618
Si continuamos son la serie, veremos que el cociente converge a 1,6180 este valor se denomina nu´mero
au´reoodeoroporqueapareceenmuchosaspectosdelanaturaleza.Estenu´meroes:
1+√5
phi= )
2
Otra forma ma´s eficiente de hallar los nu´meros de la secuencia de Fibonacci es utilizando matrices.
Escribamoselpartedelprogramaquehicimosparahallarlasecuencia
(1) while (n<6){
(2) fib=x+y;
(3) System.out.print(fib+ " ");
(4) x=y;
(5) y=fib;
(6) n++;
Enesteco´digoseveen(2)quefib=x+yyen(5)y =fib,remplazandofibqueda;
x=y;

11.2 Programandolasecuencia 229
y=x+y;
Estasecuacioneslaspodemosescribirenformamatricial:
x 0 1 x
= (11.2.1)
y ! 1 1 ! y !
DenominandoestasmatricesA,Btenemos
x
A= (11.2.2)
y !
0 1
B = (11.2.3)
1 1 !
2
0 1 0 1 0 1 1 1
= = (11.2.4)
1 1 ! 1 1 ! 1 1 ! 1 2 !
4
1 1 1 1 1 1 2 3
= = (11.2.5)
1 2 ! 1 2 ! 1 2 ! 3 5 !
a b
(11.2.6)
b a+b !
CalculandoB Bsetieneque:
·
a=a a+b by
· ·
b=b a+a b+b b.
· · ·
CalculandoA Bsetieneque:
·
x=a x+b y
· ·
y =b x+a y+b y.
· · ·
Programandoestasolucio´nconelalgoritmodemultiplicacio´nra´pidatenemos:
import java . util . ;
∗
public class Fib
{
public static void main(String [] args)
{
int n=12,a=0,b=1,x=0,y=1,temp=0;
while(n!=0)
{
if (n%2==0)
{
temp = a a + b b;
∗ ∗
b = b a + a b + b b;
∗ ∗ ∗

230 Cap´ıtulo11 Nu´merosdeFibonacci
a=temp;
n=n/2;
}
else
{
temp = a x + b y;
∗ ∗
y = b x + a y + b y;
∗ ∗ ∗
x=temp;
n=n 1;
−
}
}
System. out . println (”x= ”+x);
}
}
11.3.
Fibonacci y el tri´angulo de Pascal
Eltria´ngulodePascalseconstruyecolocandoun1arribaydosnu´merospordebajoformandountria´ngulo.
Cadanu´meroeslasumadelosdosnu´merosquetienearriba.
1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
1 5 10 10 5 1
Estetria´ngulotienevariaspropiedadesinteresantes,enlaprimeradelasdiagonaleslosvaloressontodos1.
Enlasegundadiagonallosvaloressonlasecuencia1,2,3,4,5....Unacaracter´ısticaesqueessime´tricocon
relacio´nalcentro.
Lasumadelasfilastienelapropiedaddeserlaspotenciasde2.
1 suma=20 =1
1 1 suma=21 =2
1 2 1 suma=22 =4
1 3 3 1 suma=23 =8
1 4 6 4 1 suma=24 =16
1 5 10 10 5 1 suma=25 =32
Paramostrarlarelacio´nquetieneeltria´ngulodePascalconlosnu´merosdeFibonacciescribamoselmismo
tria´ngulocontodoslosnu´merosalineadosalaizquierda:

11.4 Propiedades 231
1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
1 5 10 10 5 1
Si sumamos la primera diagonal tenemos 1. La segunda diagonal tambie´n es 1. La tercera diagonal da
1 + 1 = 2. La cuarta 1 + 3 + 1 = 5. Otra vez la secuencia de Fibonacci. Esto se puede ver que se da
debidoaquecadanu´meroeslasumadedosnu´merosanteriores.
11.4.
Propiedades
Presentamosalgunaspropiedadesdeestaserie:
1. Haymuchasformasenlasqueaparecenlosnu´merosdeFibonacci,porejemploencombinatoria,seaN
tomadodeK:
n n!
=
k ! (n k)!k!
−
0
=1
0 !
1
=1
0 !
2 2
+ =2
0 ! 1 !
3 3
+ =3
0 ! 1 !
4 4 3
+ + =5
0 ! 1 ! 2 !
5 5 4
+ + =8
0 ! 1 ! 2 !
6 6 5 4
+ + + =13
0 ! 1 ! 2 ! 3 !
7 7 6 5
+ + + =21
0 ! 1 ! 2 ! 3 !
2. Sumadeloste´rminosf +f +f +f ......+f =f +1
1 2 3 4 n n+2
3. Sumadeloste´rminosimparesf 1+f 3+f 3+f 5......+f 2n−1 =f 2n.
4. Sumadeloste´rminosparesf 2+f 4+f 6+f 6......+f
2n
=f 2n−1+1
5. Sumadeloscuadradosf2+f2+f2+f2......+f2 =f f
1 2 3 4 n n n+1
6. Diferenciadecuadradosf2 f2 =f
n+1− n−1 2n

232 Cap´ıtulo11 Nu´merosdeFibonacci
7. Dadosdosnu´merosFibonaccif ,f elma´ximocomu´ndivisordeambosnu´meroseselnu´meroFibo-
a b
naccif .Porejemplof = 21,f = 144entonceselmcd(8,12) = 4.Elmcd(21,144) = 3
mcd(fa,fb) 8 12
yelf =4
3
8. Siaesdivisibleporbentoncesf esdivisibleporf .
a b
9. Elnu´merof esparsiysolosiaesmu´ltiplode3.
a
OtrasvariantesdelaseriedeFibonacciseobtienencambiandolosvaloresiniciales,lacantidaddete´rminos
asumar,etc.Paracomprendermejorestaserieserecomiendahacerlossiguientesprogramas:
1. Escribirunprogramaparaverificarlaspropiedadesmostradas.
2. Escribirunprogramaparagenerarlaserie2,5,7,12,19
3. Escribirunprogramaparagenerarlaserie1,3,4,7,11,18
4. Escribirunprogramaparagenerarlaserie 1, 5, 6, 11, 17
− − − − −
11.5.
Nu´meros de Pisano
Enteor´ıadenu´meros,elper´ıodoPisanon,queseescribecomoπ(n),eselper´ıodoconelcuallasecuencia
delosnu´merosdeFibonaccitomadamo´dulonserepite.Existendiferentesper´ıodos,dependiendodelvalor
n que se tome para hallar el mo´dulo. El cuadro 11.1 muestra los resultados de aplicar el mo´dulo n a la
secuenciadeFibonacci.
n π(n) periodos
1 1 0
2 3 011
3 8 01120221
4 6 011231
5 20 01123033140443202241
6 24 011235213415055431453251
7 16 0112351606654261
8 12 011235055271
9 24 011235843718088764156281
10 60 011235831459437077415617853819
099875279651673033695493257291
Cuadro 11.1 Losprimeros10nu´merosdePisano
De donde sabemos que la propiedad de los nu´meros Fibonacci es que el u´ltimo d´ıgito se repite cada 60
nu´meros,cuandoaplicamoselmo´dulo10.
Con esto es suficiente hallar los primeros 60 u´ltimos d´ıgitos de los nu´meros de Fibonacci, usando un
algoritmolinealyluegohallandoelmo´dulo60sabemosqued´ıgitosera´ elu´ltimo.
Comopodemoshallarelper´ıodoπ(n).Paraestosimplementehallamoslosrestosdespue´sdehallarelmo´dulo
n.Luegoverificamosdondecomienzaarepetirselasecuencia.
Parama´sinformacio´nsobreestasecuenciapuedeleerellibro[Fisher2010]ylapa´ginaweb[Knott2010].

11.6 Losnu´merosdeLucas 233
11.6.
Los nu´meros de Lucas
Los nu´meros de Lucas es una secuencia de enteros nombrada en honor al matema´tico Franc¸ois E´douard
AnatoleLucas(1842?91)queestudiolosnu´merosdeFibonacciyotrassecuenciascomplementarias.
Los nu´meros de Lucas se obtienen comenzando con 2,1 en lugar de 0,1 como se forma sumando los dos
nu´merosanterioresaligualquelosnu´merosdeFibonacci.Losprimeroste´rminosdelaserieson:
2,1,3,4,7,11,...
Unapropiedadinteresanteesqueelnu´merodeoro
1+√5
phi= )=1,6180339887498948
2
permite hallar todos los nu´meros de la secuencia en forma directa. Tomando las potencias de nu´mero phi
phi1 ?1.618
phi2 2.618
obtenemosdirectamente: phi3 4,23 Comoveredondeandoseobtienendirectamentelosnu´merosde
phi4 6.85
phi5 11.09
Lucas.

234 Cap´ıtulo11 Nu´merosdeFibonacci
11.7.
Ejercicios
11.7.1.
JV-1142:FibonacciModificado
Unaseriepuedeserdefinidadelasiguientemanera:
Dadoloselementosny(n+1),el(n+2)elementopuedesercalculadoporlasiguienterelacio´n:
T =(T )2+T
n+2 n+1 n
Entonces,silosdosprimeroselementosdelaseriefueran0y1:
eltercerelementoes12+0=1
elcuartoelementoes12+1=2
elquintoelementoes22+1=5
...,etc.
DadotresenterosA,ByN,talquelosprimerosdoselementosdelaseriesonAyBrespectivamente,calcule
elelementonu´meroNdelaserie.
Entrada
Unau´nical´ıneaconteniendotresenterosA,B(0 A,B 2)yN(3 N 20).
≤ ≤ ≤ ≤
Salida
Unentero.EsteenteroeselelementoNu´meroNdelaserie.
Ejemplosdeentrada Ejemplosdesalida
0 1 5 5

11.7 Ejercicios 235
11.7.2.
JV-1342:FibonacciModular
Losnu´merosFibonaccison:(0,1,1,2,3,5,8,13,21,34,55,...)ysedefineconlasiguienterecurencia:
0 amp;sin=0,
F(n)= 1 amp;sin=1,

 F(n 1)+F(n 2) amp;enotroscasos.
− −
EscribaunprogramaquecalculeF(n) m´od m.
Entrada
Laentradaconsistedevarioscasosdeprueba.Laprimeral´ıneacontieneelnu´merodecasosdeprueba.Cada
casodepruebavieneenunaunal´ıneaycontienedosnu´meros(2 m 10000),(0 n 90).
≤ ≤ ≤ ≤
Salida
PorcadacasodepruebaimprimeF(n) m´od m.
Ejemplosdeentrada Ejemplosdesalida
2 5
11 7 5
11 6

236 Cap´ıtulo11 Nu´merosdeFibonacci
11.7.3.
JV-1343:PatronesdeFibonacci
Veamoselu´ltimod´ıgitodecadanu´merodeFibonacci.
0,1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,...
Lapreguntaquenoshacemosessihayunpatro´nparaestosd´ıgitos
0,1,1,2,3,5,8,3,1,4,5,9,4,3,7,0,7,...
Larespuestaessi,despue´sde60nu´merosdevuelvenarepetir,enformac´ıclica.
Enuncasoma´sgeneralpodemoshallarcadaunodelosnu´merosmo´dulo2,3,4,...
Porejemplosihallamoslosvaloresdespue´sdehallaralmo´dulo2vemosquelosrestosson0,1,1,0,1,1,0,....
Larespuestaesquecada3nu´merossevuelvearepetirlaserie.
Entrada
La entrada consiste de varias l´ıneas. En cada l´ınea hay un nu´mero 1 a 10000, que utilizaremos para
≤ ≤
hallarelmo´dulo.Laentradaterminacuandonohayma´sdatos.
Salida
Por cada l´ınea de entrada en la salida se imprimira´ un nu´mero entero que indica cada cuantos nu´meros se
repitelasecuenciaresultantedehallarelmo´duloasobrelosnu´merosdeFibonacci.
Ejemplosdeentrada Ejemplosdesalida
2 3
3 8
4 6
5 20
10 60
1000 1500

11.7 Ejercicios 237
11.7.4.
JV-1457:BaseFibonacci
Laformadeinterpretarunnu´merodecimalenbinarioesverelnu´merocomopotenciasde2.Porejemploel
nu´mero10=1010esdecir23+21.
Tambie´n puede interpretarse como una suma de nu´meros de Fibonacci. Recuerde que los nu´meros de
Fibonacciseobtienensumandolosdosnu´merosanteriores.El13eslasumade8y5.Losprimerosnu´meros
dee´stasecuenciason:
1,2,3,5,8,13,21,...,
En la base Fibonacci representamos un nu´mero como la suma de nu´meros de Fibonacci. El nu´mero 10 se
representacomo8+2.Larepresentacio´nenestabasees10010.Latablasiguientemuestracomoseobtiene
estenu´mero:
Nu´meroFibonacci 8 5 3 2 1
D´ıgitobaseFibonacci 1 0 0 1 0
Existeotrarepresentacio´nqueesutilizarlosnu´meros5,3,2quetambie´nsuman10.
La representacio´n correcta es comenzar con el Fibonacci, ma´s grande menor al nu´mero buscado. Escoger
5,3,2esincorrecto.Laimpresio´nsehaceenelmismoorden.
Entrada
Laentradaconsistedeunnu´meroenteropositivo,menora1012,terminacuandonohayma´sdatos.
Salida
Paracadacasodeprueba,enlasalidaescribaelnu´meroensurepresentacio´nenbaseFibonacci.
Ejemplosdeentrada Ejemplosdesalida
10 10010
12 10101
15 100010

238 Cap´ıtulo11 Nu´merosdeFibonacci
11.7.5.
JV-1549:FibonacciyPita´goras
ElfamosoteoremadePita´gorasindicaquelahipotenusacdeuntria´ngulorecta´ngulodeladosa,bsepuede
calcular con la formula c2 = a2 +b2. Este teorema se ha hecho tan famoso que muchos nu´meros se han
denominadospitago´ricossipuedenhallarsecomolasumadedosnu´merosenteroselevadosalcuadrado.
QuetienequeverFibonacciconPita´goras?.Bienprimerorecordemosquelasucesio´ndeFibonaccisedefine
matema´ticamente con la ecuacio´n f(n) = f(n 1)+f(n 2). Los primeros nu´meros de la serie son:
− −
0,1,1,2,3,5,8,13..etc.
Tratando de ver si se pueden encontrar nu´meros pitago´ricos formados por exclusivamente nu´meros de
Fibonacci, se ve lo siguiente: El primer nu´mero pitago´rico que se puede hallar es el nu´mero 1 = 02 +12,
el segundo es el 2 = 12+12, as´ı se forma una secuencia de nu´meros que son de Fibonacci y pitago´ricos,
simulta´neamente.Losprimeroselementosdeestaserieson:1,2,5,13....todosformadosexclusivamentecon
nu´merosdeFibonacci.
Entrada
Laentradaconsistedevarioscasosdeprueba.Laprimeral´ıneaindicacuantoscasosdepruebaexisten.Cada
casodepruebacontieneunnu´meromenoroiguala43,queindicalaposicio´nenlasecuenciadelosnu´meros
Fibonaccipitago´ricosqueremoshallar.
Salida
Imprimaenlasalidaelnu´meroFibonacci-Pitagoricoindicado.
Ejemplosdeentrada Ejemplosdesalida
0 1 5 5

12
Algoritmos de bu´squeda y clasificaci´on
12.1.
Introduccio´n
Labu´squedaylaclasificacio´ntienenunaseriedeaplicacionesquesera´ndescritasenlassiguientessecciones.
Se procedera´, de me´todos generales a casos particulares que reducen el tiempo de proceso. El proceso
de especificacio´n se realiza como se mostro´ en el cap´ıtulo anterior especificando las invariantes, pre y
post condiciones sin entrar en la demostracio´n de e´stas. Los libros de Horstman [Cay S. Horstman 2005]
proporcionanunabuenadescripcio´ndelaslibrer´ıasdeJava.Partedeestetextoprovienedellibrodelmismo
autor[Pommier1993]dondesedesarrollae´statema´ticaconunaprofundidaddiferente.
Para comprender como se derivan los algoritmos presentado se hace necesario describir los siguientes
conceptos:
Precondicio´n Son lo valores iniciales que toman las variables del programa, o tambie´n los pre requisitos
necesarios para su correcto funcionamiento. Por ejemplo puede ser que una variable no sea nula, que
losdatosestenordenados,laexistenciadeunaclase,etc.
Postcondicio´n Sonlosvaloresfinalesquetomanlasvariablesdelprograma
Todoprogramaconsistedetrespartes:
1. Inicializacio´n
2. Preservacio´ndepropiedades
3. Terminacio´n
La preservacio´n de propiedades se denomina invariante y es lo que nos permite verificar y desarrollar el
co´digo.
Noesintencio´ndeestetextoprofundizarestetema,sinembargo,esunaformaenlaqueintroduciremoslos
algoritmosparaordenarybuscar.
Cadacicloenunprogramatieneunapropiedadinvariante,estosignificaquelapropiedadquedefinamosal
principio del bucle se mantendra´ al final del mismo. Una propiedad puede ser una expresio´n matema´tica,
unarelacio´n,unaformau´ otrapropiedadquesemantieneconstante.Porejemploparaordenarusaremosla
propiedadesmayoraloselementosyaordenados.Laideaquedara´ ma´sclaraamedidaqueseexponganlos
algoritmosquesemuestranenelcap´ıtulo.
12.2.
Algoritmos de bu´squeda
La bu´squeda de elementos ha sido analizada en diferentes entornos, memoria, bases de datos, texto plano
y otros. Cada algoritmo de bu´squeda da como resultado una eficiencia diferente en funcio´n de como se
ha organizado la informacio´n. La bu´squeda en forma gene´rica se presenta como, el mecanismo de hallar
un elemento en un vector del cual solo conocemos, el nu´mero de elementos que contiene. Este algoritmo,
denominadobu´squedasecuencial,vieneespecificadocomosigue:
239

240 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
public class Sec
{
/ Programa de busqueda secuencial
∗
@ author Jorge Teran
∗
/
∗
static int buscar( int [] v, int t)
{
for ( int i = 0; i < v. length ; i++)
if (v[i] == t)
{
hallo = i ;
break;
}
return (hallo );
}
Este algoritmo realiza como ma´ximo n comparaciones por lo que se denomina algoritmo lineal, y es muy
lento.
Es necesario conocer ma´s sobre el conjunto de datos para mejorar el tiempo de bu´squeda. Este concepto
hacequesepuedanrealizarbu´squedasespec´ıficasparacadaconjuntodedatosafindemejorareltiempode
proceso.
Supo´ngase que se tiene una lista de nu´meros enteros entre 0 y n. Estos nu´meros corresponden al co´digo
de producto en un almace´n. Dado un nu´mero se quiere conocer si este pertenece al almace´n. Para esto
podemos organizar los nu´meros de varia formas. Se puede colocar la informacio´n en un vector y proceder
conelesquemadebu´squedaanteriorrealizandoncomparacionescomoma´ximo.¿Sera´ posibledecidirsiel
productoexisteenelalmace´nconunacomparacio´n?.
La respuesta es s´ı. Consideremos un co´digo n pequen˜o entonces podemos armar un vector de bits en
memoria,queindiquequenu´merosexistenycualesno.Estoreduceelnu´merodecomparacionesa1.
Se quiere cambiar la bu´squeda secuencial aprovechando algunas caracter´ısticas particulares al problema,
suponiendoquelosdatosesta´npreviamenteordenados.
Estasolucio´ndebefuncionartantoparaenteros,cadenasyrealessiempreycuandotodosloselementossean
delmismotipo.La respuesta sealmacena en un entero pque representa laposicio´n en elarreglo donde se
encuentraelelementotqueestamosbuscando, 1indicaqueelelementobuscadonoexisteenelarreglo.
−
Estabu´squedadenominadabu´squedabinaria,resuelveelproblemarecordandopermanentementeelrangoen
elcualelarregloalmacenat.Inicialmenteelrangoestodoelarregloyluegoesreducidocomparandotcon
el valor del medio y descartando una mitad. El proceso termina cuando se halla el valor de t o el rango es
vac´ıo.Enunatabladenelementosenelpeorcasorealizalog ncomparaciones.
2
La idea principal es que t debe estar en el rango del vector. Se utiliza la descripcio´n para construir el
programa.
precondicio´n el vector esta ordenado
inicializar el rango entre $0..n-1$
loop
{invariante: el valor a buscar debe estar en el rango}
si el rango es vacio
terminar y avisar que t no esta en el arreglo

12.2 Algoritmosdebu´squeda 241
calcular m que es el medio del rango
use m con una prueba para reducir el rango
si se encuentra t en el proceso de reducci´on
terminar y comunicar su posicio´n
Laparteesencialdelprogramaeslainvariantequealprincipioyfinaldecadaiteracio´nnospermitetenerel
estadodelprogramayformalizarlanocio´nintuitivaqueten´ıamos.
Seconstruyeelprogramautilizandorefinamientosucesivohaciendoquetodoslospasosrespetenlainvariante
delmismo.
Primerobuscaremosunarepresentacio´ndelrangodigamosl..uentonceslainvarianteeselrangodebeestar
entrel..u.Elpro´ximopasoeslainicializacio´nydebemosestarsegurosquerespetenlainvariante,laeleccio´n
obviaesl=0,u=n 1.
−
Codificandounprogramaconlosconceptosdetalladospreviamentetenemos:
precondicio´n x debe estar ordenado
post condici´on p especifica la posicio´n
o p es -1 cuando no existe
l=0; u=n-1
loop
{invariante: debe estar en el rango l,u}
si el rango es vacio
terminar y avisar que t no esta en el arreglo
calcular m que es el medio del rango
use m con una prueba para reducir el rango
si se encuentra t en el proceso de reducci´on
terminar y comunicar su posicio´n
Continuando con el programa vemos que el rango es vac´ıo cuando l > u. en esta situacio´n terminamos y
devolvemosp= 1.Llevandoestoalprogramatenemos:
−
precondicio´n x debe estar ordenado
post condici´on p especifica la posicio´n
o p es -1 cuando no existe
l=0; u=n-1
loop
{invariante: debe estar en el rango l,u}
if l > u
p=-1; break;
calcular m que es el medio del rango
use m con una prueba para reducir el rango
si se encuentra t en el proceso de reducci´on
terminar y comunicar su posicio´n

242 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
Ahora calculamos m con m = (l + u)/2 donde / implementa la divisio´n entera. Las siguientes l´ıneas
implicanelcomparartconx[m]enlaquehaytresposibilidades,porigual,menorymayor.Conloqueel
programaquedacomosigue:
precondicio´n x debe estar ordenado
post condici´on p especifica la posicio´n
o p es -1 cuando no existe
l=0; u=n-1
loop
{invariante: debe estar en el rango l,u}
if l > u
p=-1; break;
m=(l+u)/2;
case
x[m]< t : l=m+1;
x[m]= t : p=m: break;
x[m]> t : u=m-1
Estealgoritmoseencuentraimplementadoenelme´todobinarySearchdearrays.
12.3.
Clasificacio´n
Laclasificacio´noprocedimientodeordenaresunodelosproblemasma´simportantesenlacomputacio´ny
existenunsinnu´merodeproblemasdeprogramacio´nquerequierendeella.Acontinuacio´nsedetallanuna
seriedeaplicacionessinpretenderqueseantodas.
Co´mopodemosprobarqueenungrupodeelementosnoexistenelementosduplicados?Bienparaesto
ordenamos el conjunto y posteriormente verificamos que no existen valores tales que x[i] = x[i+1]
recorriendoelconjuntoparatodoslosvaloresdeipermitidos.
Co´mopodemoseliminarlosduplicados?Ordenamoselconjuntodedatosyluegoutilizamosdos´ındices
haciendox[j] = x[i].Seincrementaelvalordeiyj encadaiteracio´n.Cuandosehallaunduplicado
soloincrementai.Alfinalizarajustamoseltaman˜odelconjuntoalvalordej.
Supongamosquetenemosunalistadetrabajosquetenemosquerealizarconunaprioridadespec´ıfica.
Puede ser por ejemplo una cola de impresio´n donde se ordenan los trabajos en funcio´n de alguna
prioridad. Para esto ordenamos los trabajos segu´n la prioridad y luego se los procesa en este orden.
Porsupuestoquehayquetomarrecaudosalagregarnuevoselementosymantenerlalistaordenada.
Una te´cnica muy utilizada para agrupar ´ıtems es la denominada cortes de control. Por ejemplo, si se
deseaobtenerlostotalesdesueldopordepartamentoenunaorganizacio´n,ordenamoslosdatosporel
departamentoque,seconvierteenelelementodecontrolyluegocadavezquecambiaimprimimosun
total.Estosedenominauncortedecontrol.Puedenexistirvarioscortesdecontrol,porejemploseccio´n,
departamento,etc.
Sideseamoshallarlamedianadeunconjuntodedatospodemosindicarquelamedianaesta´enelmedio.
Porejemploparahallarelelementoke´simomayorbastar´ıaenaccederax[k].

12.4 Clasificacio´nenJava 243
Cuandoqueremoscontarfrecuenciasydesconocemoselnu´merodeelementosexistentesoesteesmuy
grande, ordenando y aplicando el concepto de control, con un solo barrido podemos listar todos las
frecuencias.
Pararealizarunio´ndeconjuntossepuedenordenarlosconjuntos,realizarunprocesodeintercalacio´n.
Cuandohaydoselementosigualessoloinsertamosunoeliminandolosduplicados.
Enelcasodelainterseccio´nintercalamoslosdosconjuntosordenadosydejamosunosolodelosque
existanenambosconjuntos.
Parareconstruirelordenoriginalesnecessariocrearuncampoadicionalquemantengaeloriginalpara
realizarunanuevaordenacio´npara,reconstruirelordenoriginal.
Comovimostambie´nsepuedenordenarlosdatospararealizarbu´squedasra´pidas.
12.4.
Clasificacio´n en Java
Losme´todospropiosdelJavaproveenrutinasparaordenarobjetosquefacilitaneldesarrollodeaplicaciones.
Paraordenarvectoresquepuedenserdetiposint,long,short,char,byte,floatodoubleessuficienteutilizar
laclaseArraysconelme´todosort,elsiguienteejemplogenera10nu´merosalazarylosordena.
import java . util . ;
∗
/
∗∗
Programa ordenar enteros
∗
utilizando el metodo de java
∗
@author Jorge Teran
∗
/
∗
public class SortVect
{
public static void main(String [] args)
{
int [] x = new int [10];
Random gen = new Random();
// Generar 10 nu´meros enteros entre 0 y 100
for ( int i = 0; i < 10; i++)
x[i] = gen. nextInt (100);
// Ordenar en forma ascendente
Arrays . sort (x);
// mostrar los nu´meros ordenados
for ( int i = 0; i < 10; i++)
System. out . println (x[i ]);
}
}
Cuando se requiere ordenar un objeto se hace necesario crear un mecanismo para comparar los elementos
delobjeto.ConstruyamosunaclasePersonaquealmacenenombre,apellidoynota.
import java.util.*;
class Persona {
private String nombre;

244 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
private String apellido;
private int nota;
public Persona(String no, String ap, int n) {
nombre = no;
apellido = ap;
nota = n;
}
public String getNombre() {
return nombre;
}
public String getApellido() {
return apellido;
}
public int getNota() {
return nota;
}
}
ParacreardiferentesinstanciasdePersonaseprocedecomosigue:
Persona[] alumnos = new Persona[3];
alumnos[0] = new Persona("Jose","Meriles", 70);
alumnos[1] = new Persona("Maria","Choque",55);
alumnos[2] = new Persona("Laura","Laura", 85);
Siserequiereordenare´stosalumnospornotanoesposibleutilizardirectamenteArrays.sort(alumnos)dado
queelme´tododeclasificacio´nnoconocecua´lesyque´ camposcompararpararealizarelordenamiento.
Porestoesnecesarioprimeramenteescribirunme´todoqueresuelvaelproblema.Ennuestroejemplocreamos
el me´todo compareTo. Este nombre es un nombre reservado de Java y lo que realiza es una sobrecarga de
me´todoreemplazandoelme´tododeJavaconelnuestro.
Losvaloresquedebedevolverson 1cuandoesmenor,0cuandoesigualy1cuandoesmayor.Loquehace
−
esteme´todoescompararelvalorpresenteconotropasadoalarutina.Estarutinautilizaelme´todoqsortpara
ordenarlosvalores.Estarutinaquedacomosigue:
public int compareTo(Persona otro){
if (nota < otro.nota) return -1;
if (nota > otro.nota) return 1;
return 0;
}
Adema´sesnecesarioespecificarquelaclasepersonaincluyeelme´todoComparableyseespecificaas´ı:
class Persona implements Comparable<Persona>

12.4 Clasificacio´nenJava 245
Elprogramafinalquedaimplementadoenelsiguienteco´digo:
import java . util . ;
∗
/
∗∗
Programa ordenar objetos
∗
utilizando el metodo de java
∗
@author Jorge Teran
∗
/
∗
public class OrdObjeto
{
public static void main(String [] args)
{
Persona [] alumnos = new Persona [3];
alumnos[0] = new Persona(”Jose”, ”Meriles”, 70);
alumnos[1] = new Persona(”Maria”, ”Choque”, 55);
alumnos[2] = new Persona(”Laura”, ”Laura”, 85);
Arrays . sort (alumnos);
for (Persona e : alumnos)
System. out . println (”Nombre=” + e.getNombre()
+ ”, Apellido= ” + e. getApellido ()
+ ”, nota=” + e. getNota ());
}
}
class Persona implements Comparable<Persona>
{
private String nombre;
private String apellido ;
private int nota;
public Persona(String no, String ap , int n)
{
nombre = no;
apellido = ap;
nota = n;
}
public String getNombre()
{
return nombre;
}
public String getApellido ()
{
return apellido ;

246 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
}
public int getNota ()
{
return nota;
}
public int compareTo(Persona otro)
{
if (nota < otro . nota)
return 1;
−
if (nota > otro . nota)
return 1;
return 0;
}
}
12.5.
Algoritmos de clasificaci´on
Dadoqueellenguajeyaincluyeunsoportepararealizarclasificacionesconunalgoritmoparecequenoes
necesariorevisaralgoritmosdeclasificacio´n.Enlarealidadexistenproblemasquepuedenserresueltosma´s
eficientementeconunalgoritmoespec´ıfico.Estoselograconociendocomoesta´nlosdatosquepretendemos
procesar.
Losalgoritmosparaordenarseclasificanenalgoritmosgeneralesyparticulares.Losalgoritmosgeneralesse
pueden aplicar sin importarnos como son los datos, en cambio los algoritmos particulares son aplicables a
casosespecialesparaobtenerunmejortiempodeproceso.
Entrelosalgoritmosgeneralesseexplicanlosme´todosdeclasificacio´nporinsercio´n,seleccio´n,qsort,yel
deburbuja.
Para entender los diferentes algoritmos de ordenar es necesario comprender como establecer la invariante
encadaunodelosme´todos.Paraestoconsideraremosquelosdatosaordenarcorrespondenalejey deun
gra´ficobidimencionalylaposicio´ndelvectoralejex.Verlafigura12.1.
Figura 12.1 Representacio´ndeunasecuenciadedatos

12.5 Algoritmosdeclasificacio´n 247
Estegra´ficorepresentalosdatosiniciales,esdecir,laprecondicio´nquevienedadaporlafigura12.2:
Figura 12.2 Precondicio´ndeunasecuenciadedatos
Unavezordenadostodosloselementos,lafigura12.3querepresentaalapostcondicio´neslasiguiente:
Figura 12.3 Postcondicio´ndeunasecuenciadedatos
12.5.1.
Me´tododelaburbuja
El me´todo de la burbuja es el ma´s simple y el ma´s antiguo. Tambie´n hay que mencionar que es el me´todo
ma´slentoparaordenar.
El me´todo consiste en comparar todos los elementos de la lista con el elemento de su lado. Si se requiere
se realiza un intercambio para que este´n en el orden previsto. Este proceso se repite hasta que todos los
elementoseste´nordenados.Valedecirque,enalgunapasadanoserealizaningu´nintercambio.
Elco´digoparaestealgoritmoeselsiguiente:
void Burbuja ( int [] x)
{

248 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
Figura 12.4 Invariantedeclasificacio´nporinsercio´n
int i , j , temp;
int n=x. length ;
for (i = (n 1); i >= 0; i )
− −− {
for (j = 1; j <= i ; j++)
{
if (x[j 1] > x[j ])
− {
temp = x[j 1];
−
x[j 1] = x[j ];
−
x[j] = temp;
}
}
}
Comoseveenelprogramaenelprimercicloserecorrentodosloselementos.Elsegundocicloseencarga
dequeelu´ltimoelementoseaelmayordetodos.
Analizandoelprogramasepuededeterminarque,eltiempodeprocesoenelcasogeneralesproporcionalal
cuadradodelacantidaddeelementos.Podemosmencionarcomounaventajalasimplicidaddelacodificacio´n
ycomodesventajalaineficienciadelalgoritmo.
Existen otros me´todos que tambie´n tienen un tiempo similar pero que son mucho ma´s eficientes que
mencionamosacontinuacio´n.
12.5.2.
Clasificacio´nporinsercio´n
Cuandosetieneunconjuntodecartasenlamanoloquehacemosestomarunacartaybuscarsuubicacio´ne
insertarlaensusitiohastaordenartodas.Parae´stopodemossuponerqueelprimerelementoesta´ensulugar
yprocederacolocarlossiguientesenfuncio´ndelprimerelemento.
Representandogra´ficamenteelme´todoobtenemos(verfigura12.4):Lainvarianteindicaquelosvaloreshasta
iesta´nordenadosylosdatosposteriorespuedensermenoresomayoresqueelu´ltimodatoyaordenado.
void Insercion ( int [] x)
{
int i , j , temp;
int n = x. length ;
for (i = 1; i < n; i++)
{
// los datos estan ordenados hasta i

12.5 Algoritmosdeclasificacio´n 249
for (j = i ; j > 0 && x[j 1] > x[j ]; j )
− −− {
temp = x[j 1];
−
x[j 1] = x[j ];
−
x[j] = temp;
}
}
}
Paraexplicarelfuncionamientodelalgoritmosupongamosqueinicialmentetenemoslasiguientesecuencia
denu´meros
624697030
Inicialmente suponemos que el primer valor es el menor y lo insertamos en la primera posicio´n que, es el
lugar donde estaba inicialmente, luego se toma el siguiente valor y se ve si le corresponde estar antes o
despue´s,enelejemploseproduceunintercambio
466297030
En la siguiente iteracio´n tomamos el 97 y se ve que, no debe recorrerse hacia adelante por lo que no se
haceningu´nintercambio.Luegoserealizalomismoconelsiguienteelementorecorriendotodoelvectore
insertandoelelementoenellugarapropiado,obteniendo
046629730
estoserepitehastaobtenerelvectorordenado.
La ventaja de este algoritmo es que es ma´s simple que, el anterior y au´n cuando su tiempo de proceso es
tambie´n proporcional a n2 es ma´s eficiente y puede afinarse para ser ma´s eficiente. El co´digo siguiente
muestra el algoritmo mejorado para ser ma´s eficiente. El tiempo de proceso sigue siendo proporcional a
O(n2)
begin center
\ { }
begin verbatim
\ { }
void Insercion2( int [] x)
{
int i , j , temp;
int n = x. length ;
for (i = 1; i < n; i++)
{
// los datos estanordenados hasta i
temp=x[i ];
for (j = i ; j > 0 && x[j 1] > temp; j )
− −− {
x[j] = x[j 1];
−
}
x[j] = temp;
// con esta asignacion restablecemos la invariante
}
}
end verbatim
\ { }
end center
\ { }

250 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
Figura 12.5 Invariantedeclasificacio´nporseleccio´n
Comoseobservasehamejoradolapartequecorrespondeaconstruirelespacioparaintroducirelelemento
siguientereduciendoelnu´merodeintercambios.
12.5.3.
Ordenacio´nporseleccio´n
Enelalgoritmodeinsercio´nlainvarianteindicaquelosvaloresposterioresal´ındiceipuedensermayores
o menores que el u´ltimo valor ordenado. Podemos cambiar esta invariante haciendo que el u´ltimo valor
ordenadoseamenorquetodosloselementosporordenar.Estoserepresentagra´ficamentecomosigue(ver
figura12.5):
Paraimplementarelconceptoexpresadoenlainvarianteseescogeelelementoma´spequen˜oysereemplaza
porelprimerelemento,luegorepetirelprocesoparaelsegundo,terceroyas´ısucesivamente.Elresultadoes
elsiguienteprograma
void Seleccion( int [] x)
{
int i , j ;
int min, temp;
int n = x. length ;
for (i = 0; i < n 1; i++)
− {
min = i ;
for (j = i + 1; j < n; j++)
{
if (x[j] < x[min])
min = j ;
}
temp = x[i ];
x[i] = x[min];
x[min] = temp;
}
}
Como se observa este algoritmo es similar al algoritmo de insercio´n con tiempo similar y proporcional a
O(n2)

12.5 Algoritmosdeclasificacio´n 251
Figura 12.6 Invariantedeclasificacio´nra´pida
12.5.4.
Algoritmodeclasificacio´nra´pida
Elqsortcuyonombreeningle´sesQuickSortotambie´ndenominadoalgoritmodeclasificacio´nra´pidayafue
publicada por C.A.R. Hoare en 1962 y se basa en dividir el vector en dos mitades utilizando un elemento
denominadopivotedetalformaquetodosloselementosmayoresalpivoteeste´nenunvectorylosrestantes
enelsegundovector.Comopivoteinicialsepuedetomarelprimerelementoounoalazar.
Elsiguientelafigura12.6muestralainvariante,vemosqueparacadapuntolosvaloresdeladerechasiempre
sonmayores.
Esteprocesoserepiteenformarecursivahastatenerelvectorordenado.Apartirdeesteenfoquepodemos
realizarunaprimeraaproximacio´naloquevieneserelalgoritmo:
Ordenar (l,u){
if (u >= l) {
hay como maximo un elemento
por lo tanto no hacer nada
}
hallar un pivote p para dividir en vector en dos
Ordenar (l,p-1)
Ordenar (p+1,u)
}
Aqu´ıcomodijimoselproblemaesencontrarelpuntodeparticio´ndenominadopivote.Utilizandoelconcepto
quelainvarianteesque:losvaloresentrex[m]yx[i]sonmenoresalpivotex[l]podemosconstruirelsiguiente
co´digoparahallarelpivote.
int m = l;
//invariante los valores entre x[m] y x[i]
//son menores al pivote x[l]

252 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
for (int i = l + 1; i <= u; i++) {
if (x[i] < x[l])
{
temp = x[++m];
x[m] = x[i];
x[i] = temp;
}
}
temp = x[l];
x[l] = x[m];
x[m] = temp;
Supongamosquetenemoslossiguientesdatos:
27281811187807
Iniciamos un contador m en el primer valor y tomando x[l] = 27 como pivote y se recorre el vector
comparando cada uno de los valores con el pivote haciendo un intercambio entre (m+1) y la posicio´n del
vector,obteniendoenelprimerintercambioentreelnu´mero2queesmenorqueelpivoteyelnu´merodela
posicio´nmqueescasualmenteel2,obteniendo:
27281811187807
Elsegundointercambioesentreel11queesmenorqueelpivoteyel81obteniento:
27211818187807
Eltercerintercambioseproduceconel7yel81obteniendo
27211781878081
Para finalizar intercambiamos el pivote con la posicio´n del u´ltimo nu´mero menor al pivote, obteniendo un
vectordondetodosloselementosmenoresalpivoteesta´nalaizquierdaylosmayoresaladerecha.
72112781878081
Esteprocesosepuederepetirrecursivamenteparaelvectoralaizquierdadelpivoteyparaelqueesta´ ala
derechaobteniendofinalmente:
private void qsort(int[] x, int l, int u) {
if (l >= u)
return;
int m = l, temp;
//invariante los valores entre x[m] y x[i]
// son menores al pivote x[l]
for (int i = l + 1; i <= u; i++) {
if (x[i] < x[l])
{
temp = x[++m];
x[m] = x[i];

12.5 Algoritmosdeclasificacio´n 253
x[i] = temp;
}
}
temp = x[l];
x[l] = x[m];
x[m] = temp;
qsort(x, l, m - 1);
qsort(x, m + 1, u);
}
Laclasificacio´nra´pidaesmuchoma´seficienteconuntiempoproporcionalnlog(n),quenoespropo´sitode
estetextoprobar.
Aunquenosedivideexactamentealamitadsehatomadoestevalorparamostrarcomomejoralaeficiencia
.Enlarealidadsepuedemejorarenfuncio´ndecomoesta´ elconjuntodedatosycomoseeligealpivote.
Enelcasodequeelvectoreste´ previamenteordenadoeltiempodeprocesosera´ mayor.Elprocesodeelegir
un pivote aleatoriamente produce un algoritmo ma´s estable. Es posible optimizar el me´todo de ordenacio´n
ra´pidaperonosetratara´ eneltexto.Cuandounorequiereunalgoritmodeestascaracter´ısticasnormalmente
serecurrealasrutinasyaimplementadasenlaslibrer´ıasdellenguaje.
Se pueden mejorar au´n ma´s los algoritmos de clasificacio´n? En casos particulares se puede obtener algo-
ritmos proporcionales a O(n) en el caso ma´s general, el mejor algoritmo es proporcional a nlog(n). Una
demostracio´nsepuedeleereneltextode[GillesBrassard1996]
12.5.5.
Algoritmoslineales
Considerelassiguientescondicionesparalosdatosdeentrada,sedisponedememoria,suficiente,losdatos
son enteros positivos sin repeticio´n en el rango de 0 a N, donde N es el nu´mero ma´ximo existente. Para
ordenarestosnu´merossepuedeutilizarcualquieradelosalgoritmosdescritosparaordenar.
Paramejorarelprocesodeordenarconsideremoslasiguienteestructura
BitSet a = new BitSet(max + 1);
Sicadaposicio´ndelvectorrepresentaaunodelosnu´merosdelvectorseutilizaunbitparaalmacenarcada
unodelosnu´meros.Enestecasoesposibleleerlosnu´merosdeentradayencenderelbitquelecorresponde.
Recorriendoelvectorsepuedenimprimirlosnu´merosalosquecorrespondenlosbitsencendidosenforma
ordenada.
Elresultadoproporcionaelsiguientealgoritmo.
public void bitSort ( int [] x)
{
int max=0, j=0;
for( int i =0; i< x. length ; i++)
{
if (x[i] > max)
max=x[i ];
}
BitSet a = new BitSet(max + 1);
// Hasta aqui todos los valores de

254 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
// a estan en cero
for( int i =0;i< x. length ; i++)
a. set (x[i ]);
for( int i =0;i<= max; i++)
{
if (a. get(i ))
x[j++]=i ;
}
}
Analizando el algoritmo se ve que se tienen tres ciclos que recorren todos los datos dando un tiempo de
ejecucio´nproporcionalaO(n).
Comoseveenesteme´todoantesdeaplicarelalgoritmoyaconocemoslaposicio´nquecadaelementodebe
tomar.Enestoscasossepuededesarrollaralgoritmosdetiempolineal.
Otroejemplodeclasificacio´nentiempolinealeselproblemadeordenarlabanderadeBolivia.Supongamos
quetenemosunabanderaquetieneloscoloresdesordenados(precondicio´n),talcomomuestralaimagen:
Unavezordenado(postcondicio´n)elresultadoaobtenerser´ıa
Paraordenarutilizaremoslasiguienteinvariante:
Para resolver esteproblema ya conocemos el lugar exacto de cada uno de los colores de labandera. Rojos
alaizquierda,amarillosalcentro,yverdesaladerecha.Elprocesoquesesigue,manteniendolainvariante
quenosdicequedesdeelu´ltimoamarillohastaelprimerverdenoesta´ ordenado.
Llevamossucesivamentelosrojosalaizquierdaylosverdesaladerecha.Loamarillosquedanalcentropor
loquequedaordenado.Elprogramajavaejemplificaelproceso:
/
∗∗
Programa para ordenar la bandera de Bolivia
∗
∗
@author Jorge Teran
∗
∗
/
∗
public class Bandera
{
public static final void main(String [] args)

12.5 Algoritmosdeclasificacio´n 255
throws Exception
{
char [] bandera = ’R’ , ’A’ , ’A’ , ’V’ ,
{
’A’ , ’V’ , ’V’ , ’R’ , ’A’ , ’R’ ;
}
for ( int i = 0; i < 10; i++)
System. out . print (bandera[i] + ” ”);
System. out . println (””);
int r = 0, a = 0, v = 10;
char t ;
while (a != v)
{
if (bandera[a] == ’R’)
{
t = bandera[r ];
bandera[r] = bandera[a];
bandera[a] = t ;
r++;
a++;
else if (bandera[a] == ’A’)
} {
a++;
else if (bandera[a] == ’V’)
} {
t = bandera[a];
bandera[a] = bandera[v 1];
−
bandera[v 1] = t ;
−
v ;
−−
}
}
for ( int i = 0; i < 10; i++)
System. out . print (bandera[i] + ” ”);
System. out . println (””);
}
}
Esta´ probado que cualquier algoritmo basado en comparaciones toma un tiempo O(nlogn). ¿Co´mo es
posible que ordenar la bandera tome un tiempo lineal? La respuesta es que en el proceso conocemos la
posicio´ndeloselementosdelabandera.
12.5.6.
Laboratorio
Con la finalidad de probar experimentalmente los algoritmos de clasificacio´n implemente los algoritmos y
lleneelcuadrosiguiente:

256 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
Taman˜o 10 102 103 104 105 106
Burbuja
Insercio´n
Insercio´n2
Seleccio´n
Quicksort
DelJava
Bitsort
12.6.
Ejemplo de aplicacio´n
Launidaddecontabilidadtieneunacantidaddecomprobantesc,queesta´nnumeradosdesde0 c 1000.
≤ ≤
Le han pedido leer todos los nu´meros de comprobantes 0 n 1010 y contar cuantos nu´meros de
≤ ≤
comprobantesesta´nduplicados.Laentradadedatosconsistedevarioscasosdeprueba.Cadacasodeprueba
comienza con un nu´mero n entero que indica la cantidad de comprobantes. Luego vienen n nu´meros de
comprobantes.Loscasosdepruebaterminancuandonescero.
Ejemplo de entrada
10
12 88 77 3 50 12 86 77 3 55
5
1 2 3 4 5
6
1 1 1 1 1 1
0
Ejemplo de salida
3
0
5
Pararesolverelproblemaprimerodebemosleerenunvectorlosnu´merosdecomprobantes.Seguidamente
ordenamos el vector. Como ahora esta´n ordenados es suficiente comparar un valor con el anterior. Si son
igualesesta´nduplicados.Despue´sderecorrerelvectorseimprimelacuenta.Elprogramasiguienteresuelve
elproblema.
import java . util . ;
∗
public class programa2
{
public static void main(String [] args)
{
Scanner lee = new Scanner(System. in );
for ( int i=lee . nextInt (); i>0;i=lee . nextInt ())
{
int [] n = new int [i ];
for( int j=0;j<i ; j++)

12.6 Ejemplodeaplicacio´n 257
n[j]=lee . nextInt ();
Arrays . sort (n); // ordenar
// comparar un elemento con el anterior
int contar=0;
for ( int j=1;j<i ; j++)
{
if (n[j]==n[j 1])
−
contar++;
}
System. out . println (contar );
}
}
}

258 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
12.7.
Ejercicios
12.7.1.
JV-1029:EscogerEquipos
Setieneunalistadejugadoresconlosqueconformaremosequipos.Setienedecadajugadorunnu´meroque
calificasucapacidaddejuego.Elnu´meroma´sgranderepresentauncapacidadmayor
Paraescogerdosequiposseseleccionandoscapitanes,elprimeronaturalmenteescogealquejuegamejor.
Luegoelsegundocapita´nescogedelosquequedanelquejuegamejoryas´ısucesivamente.
Veamosunejemplo:losjugadoresvienencomosigue:5,7,8,4,2,elprimercapita´nescoger´ıael8,elsegundo
el7,as´ıhastaquenoquedenjugadores.Conesteprocesoelequipounotendr´ıaalosjugadoresconcapacidad
8+5+2=15 y el segundo equipo 7+4=11. Se quiere mostrar en pantalla la diferencia en valor absoluto de
ambassumas15-11=4
Entrada
La entrada consiste en mu´ltiples casos de prueba. Cada caso de prueba contiene entre 1 y 50 nu´meros
separadosporunespacioenunal´ınea.Laentradaterminacuandonohaymasdatos
Salida
Por cada caso de prueba escriba en la salida una l´ınea con la diferencia en valor absoluto de la suma de la
capacidaddejuego.
Ejemplosdeentrada Ejemplosdesalida
5 7 8 4 2 4
100 100
1000 1000 0
9 8 7 6 2
1 5 10 1 5 10 0

12.7 Ejercicios 259
12.7.2.
JV-1031:Mediana
Enunconjuntodenu´merosdistintoslamedianaesunelementoMdetalformaqueelnu´merodeelementos
mayoresaMsonexactamenteigualalnu´merodeelementomenoresaM.
Por ejemplo dato el conjunto 1, 4, 2, 5, 7 la mediana es 4 porque hay dos elementos el 7 y el 5 que son
mayoresa4ydoselementosel1yel2menoresa4.
Elconjunto1,5,8,3notienemedianaporqueningu´nelementosatisfaceladefinicio´nanterior.
Entrada
Laentradaconsistedevarioscasosdeprueba.Cadacasodepruebavienenendosl´ıneas.Laprimeral´ınea
contieneelnu´merondeelementosdelconjunto.Lasegundal´ıneacontienennu´merosenterosseparadospor
unespacio.Laentradaterminacuandonohayma´sdatos.
Salida
Porcadacasodepruebaescribaenunal´ınealamedianadelconjuntosiexisteo-1sinoexiste.
Ejemplosdeentrada Ejemplosdesalida
5 4
1 4 2 5 7 -1
4 7
1 5 8 3 -1
1
7
2
7 12

260 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
12.7.3.
JV-1058:Ordenandonu´meros
Te dire´ varios nu´meros, y quiero que los imprimas ordenados ascendentemente. (el menor se imprime
primero,yelmayorseimprimeu´ltimo).
Entrada
Enunal´ınea,setedara´ unnu´meroentero1 n 50indicandolacantidaddecasosdeprueba.
≤ ≤
Enlasiguientel´ınea,setedara´ unnu´meroentero1 a 50,indicandocua´ntosnu´merosexistenenlalista
≤ ≤
denu´merosquedebesordenar.
En la siguiente l´ınea, y separados entre s´ı por un espacio, se te dara´n a nu´meros enteros dentro del rango
[ 103,103]
−
Salida
Por cada caso de entrada, debes imprimir una l´ınea con los nu´meros enteros que se te dieron de entrada
ordenados ascendentemente, imprime un espacio despue´s de cada nu´mero y un salto de l´ınea despue´s de
imprimirtodoslosnu´merosconsurespectivoespacio.
Ejemplosdeentrada Ejemplosdesalida
3 0 1 2 3 4 5 6 7 8 9
10 1 2 3 4 5
1 9 4 8 7 6 3 2 5 0 1 100
5
5 4 3 2 1
2
100 1

12.7 Ejercicios 261
12.7.4.
JV-1093:IntercambiodeTrenes
Enunaantiguaestacio´ndeferrocarril,ustedtodav´ıapuedeencontrarunodelosu´ltimosintercambiadoresde
trenes.Unintercambiadordetrenesunempleadodelferrocarril,cuyau´nicafuncio´nesladereorganizarlos
vagonesdelostrenes.
Una vez que los carros esta´n organizados en el orden o´ptimo, el conductor del tren todo lo que tiene que
hacer,esdejarlosvagones,unoporuno,enlasestacionesparalasquecorrespondelacarga.
El t´ıtulo intercambiadores de trenes se deriva de la primera persona que llevo´ a cabo esta tarea, en una
estacio´n cerca de un puente del ferrocarril. En lugar de abrir verticalmente, el puente girar, sobre un pilar
en el centro del r´ıo. Despue´s de girar el puente de 90 grados, los barcos pod´ıan pasar a la izquierda o a la
derecha.
El primer intercambiador de trenes hab´ıa descubierto que el puente puede ser operado con un ma´ximo de
dos vagones en el. Al girar el puente de 180 grados, cambiado el lugar de los vagones, lo que le permite
reorganizarlosmismos(comoefectosecundario,losvagonesquedanenladireccio´nopuestaperolosvagones
detrensepuedemoverencualquierdireccio´n,as´ıqueleimporta).
Ahora que casi todos los intercambiadores de vagones han fallecido la compan˜´ıa desea automatizar su
operacio´n. Parte del programa a ser desarrollado consiste en una rutina que decide, para¡un tren dado, el
nu´merodeintercambiosdedosvagonesadyacentes,detalformadeordenareltren.Sutrabajoescrearesta
rutina.
Entrada
Laprimeral´ıneadelaentradaeselnu´merodecasosdepruebaN.Cadacasodepruebaconsistededosl´ıneas
de entrada. La primera contiene un nu´mero entero L que especifica la longitud del tren. La segunda l´ınea
consistedeunapermutacio´ndenu´merosentre1yL,indicandoelordenactualdelosvagones.Losvagones
debenserordenadosdetalformaqueel1vieneantesdel2yas´ısucesivamente,conelvago´nLalfinal.
Salida
Paracadacasodepruebaescribaunnu´meroenunal´ıneaquerepresentaelnu´meroo´ptimodeintercambio.
Ejemplosdeentrada Ejemplosdesalida
3 1
3 6
1 3 2 1
4
4 3 2 1
2
2 1

262 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
12.7.5.
1333:EasySuffixArray
EnCienciasdelaComputacio´nunarreglodesufijosesunarregloordenadodetodoslossufijosdeunacadena
dada.Estaestructuradedatosesmuysimple,perosinembargoesmuypoderosayesusadaenalgoritmosde
compresio´ndedatosydentrodelcampodelabioinforma´tica,indizacio´ndetextoscompletos,entreotros.
Porejemplodadalacadena”banana”lossufijosdeestacadenason:
banana
anana
nana
ana
na
a
Ysilosordenamoslexicograficamentesetiene:
a
ana
anana
banana
na
nana
Elarray ”a”,”ana”,”anana”,”banana”,”na”,”nana” seraelsuffixarraydelacadena”banana”.
{ }
Setepedeobtenerelsuffixarraydeunacadenadadaenlaentrada,existenalgoritmosmuyeficientespara
obtenerelsuffixarraydeunacadenaperoenestaocasio´nnoestamosinteresadosenellos.
Entrada
UnasolacadenaSsinespaciosdelongitudN(1 N 100).Lacadenasoloconstadeletrasminu´sculas.
≤ ≤
Salida
Ncadenas,unacadenaencadal´ınea,lascualesrepresentanelsuffixarraydelacadenadelaentrada.

12.7 Ejercicios 263
Ejemplosdeentrada Ejemplosdesalida
banana a
ana
anana
banana
na
nana

264 Cap´ıtulo12 Algoritmosdebu´squedayclasificacio´n
12.7.6.
1191:SumaExacta
Tedanunalistadepreciosdejuguetes,yuncupo´ndecompraqueteregalaron.
Comoese´pocaderegalosdebescomprardosregalosyquieresutilizarelcupo´n.
Obviamentequieresutilizarelcupo´ncompletamenteporqueladiferenciaquenosegastasepierde.
Sequierequeelprimerjugueteseaeldemenosvalorposible.yelsegundoeldemayorvalor.
Entrada
Cadaentradacomienzacon2 N 10000,eln[umerodejuguetesdisponibles.Lassiguientelineatendra´
≤ ≤
N enteros representando el valor de un juguete. Cada juguete cuesta menos de 1000001. Luego sigue una
l´ıneaconelmontoMdelcupo´n.Laentradaterminacuandonohayma´sdatos.
Salida
ParacadacasodepruebadebeimprimirIyJquerepresentanlospreciosdelosjuguetescuyasumaI+J=M.
Sinoexisteunasolucio´nimprima-1.
Ejemplosdeentrada Ejemplosdesalida
2 40 40
40 40 2 8
80
5
10 2 6 8 4
10

12.7 Ejercicios 265
12.7.7.
JV-1379:JuegodeNin˜os
Existenmuchosjugosparanin˜os.Estosjuegosmuysimplesdejugarperonotansimplesdeconstruir.Este
juegoconsisteendarNnu´merospositivosaunjugador.Eljugadordebeunn[umerograndeconcatenando
los nu´meros uno detra´s del otro. Por ejemplo hay 4 nu´meros tales como 123, 124, 56, 90 entonces se
puede construir los siguientes enteros 1231245690, 1241235690, 5612312490, 9012312456, 9056124123.
Dehechosepuedenconstruir24deestosenteros.Elenteroma´sgrandequesepuedeconstruires905612412.
ParaesteProblemaconsidereelordenlexicogr[aficodelosnu´meroscuandosontomadoscomocadenas.
Entrada
La entrada comienza con un numero positivo N y en las siguientes N lineas hay N nu´meros positivos que
terminancuandoN=0,quenoseprocesa.
Salida
Porcasodepruebausteddebeimprimirelenteroma´sgrandequesepuedaconstruirutilizandolosNenteros.
Ejemplosdeentrada Ejemplosdesalida
4 9056124123
123 124 56 90 90956124123
5 99999
123 124 56 90 9
5
9 9 9 9 9
0

13
Recursividad
13.1.
Estructura de datos pila
Paraentendercomofuncionanlosprocesosrecursivoexplicaremosbrevementeenqueconsisteunaestructura
dedatosquesedenominapila.
Unapilaesunarregloquepermitedosoperacionesba´sicas.Insertarunvaloralapilayremoverunvalorde
lapila.Lacaracter´ısticadeestasoperacionesesquecadavezqueinsertamosunvaloralapilaelelemento
insertado se coloca encima de los dema´s. Por ejemplo si tenemos los elementos a,b,c,d que queremos
insertaraunapilalaformaenlaqueestoocurrees:
c
b b
a a a
Estadodela Estadodela Estadodela Estadodela
pila piladespue´sde piladespue´sde piladespue´sde
insertara insertarb insertarc
Cadavezqueremovemoslapiladecreceysequitaelelementodeencima.
c
b b
a a a
Estadodela Estadodela Estadodela Estadodela
pila piladespue´sde piladespue´sde piladespue´sde
remover remover remover
Comosepuedeapreciarsiningresamosalapilaa,b,c,dalmomentodeextraertodoslosvalorestendremos
d,c,b,alosvaloresinvertidos.
Esta estructura se utiliza en todas las llamada recursivas. Las variables son guardadas en una estructura de
datosdepilayrecuperadascuandoterminalarecursio´n.
Enlosprocesosrecursivosdenominamospiladerecursio´natodoslosvaloresquesealmacenanenunapila
encadavezqueunprocedimientosellamaas´ımismo.
13.2.
Introduccio´n
Laste´cnicasdeprogramacio´nbasadasenciclossedenominanprogramasiterativos.
Losprogramasquedescribenaccionesrepetitivasbasadasenllamarseasimismo,sedenominanprogramas
recursivos.
Losproblemasrecursivoslosrepresentamosconecuacionesderecurrencia,ydelamismaformaenlaque
sepresentanestasecuacioneslosprogramasrecursivosdebentenerdospartes:
267

268 Cap´ıtulo13 Recursividad
Casobase Elcasobasedebesertansimplequepuedeserresueltosinunallamadarecursiva.
Casorecursivo Elcasorecursivoinvolucraconvertirelproblemaaotroma´ssimplequepuedeser
resueltoporunallamadarecursiva,esdecirllamandoseasimismo.
El caso base es el que termina el proceso recursivo. Algunos problemas involucran mu´ltiples casos base y
recursivos,sinembargo,debeexistiralmenosunodecadacaso.Paraescribirprogramasrecursivosexisteun
modelogeneral,quesemuestraenelalgoritmo1.
Algoritmo1:Modeloparaconstruirproblemasrecursivos
Problema(parametros)
if((parametros=algunvalor))
//casobasequeterminalarecursio´n;
.........;
else
//casorecursivo;
.........;
Las ecuaciones de recurrencia son similares a la induccio´n matema´tica. Primero necesita conocer como
resolver un caso base, para n = 0, n = 1. Luego asumiendo que conoce como construir un problema de
taman˜on 1,sebuscaunmododeobtenerlasolucio´ndetaman˜onapartirdelasolucio´ndetaman˜on 1.
− −
Pararesolverunproblemarecursivosesugiere:
Definirunproblemaenbaseaunproblemasimilaryma´spequen˜o.
Describircomocadarecursio´nreduceeltaman˜odelproblema.
Definirlainstanciadelproblemaquepuedeservircomocasobase.
Verificarqueamedidaqueelproblemadisminuyesepuedellegaralcasobase.
.
13.3.
C´alculo del factorial
Utilizando un ejemplo sencillo se muestra como se construye un programa recursivo. Consideremos el
problemadehallarelfactorial.Matema´ticamenteseloescribeconunaecuacio´nderecurrenciacomosigue:
1 sin=0
factorial(n)= (13.3.1)
( n factorial(n 1) sin>0
∗ −
Como se ve en la definicio´n existe un caso base, que es cuando n = 0. y el caso recursivo simplifica el
problemareduciendoeltaman˜o,estoes,reducirnenuno.
Utilizandolaplantillaprimerocodificamoselcasobaseobteniendoelalgoritmo2
Comoveelcasobaseesunatranscripcio´ndirectadelenunciado.Luegocontinuamosconlaparterecursiva,
ycodificamoselcasorecursivocomoseveenelalgoritmo3:
Paraprobarelprogramapodemosescribirunprogramaquenospermitira´nverificarlassolucionestalcomo
semuestraenelalgoritmo4

13.3 Ca´lculodelfactorial 269
Algoritmo2:Ca´lculodelfactorialrecursivamente
Factorial(n)
if(n=0)
//casobasequeterminalarecursio´n;
return1;
else
//casorecursivo;
.........;
Algoritmo3:Completandoelcasorecursivo
Factorial(n)
if(n=0)
//casobasequeterminalarecursio´n;
return1;
else
//casorecursivo;
returnn*factorial(n-1);
Algoritmo4:Pruebadeprogramaparacalcularfactorialdelalgoritmo
imprimir(Factorial(2));
imprimir(Factorial(3));
imprimir(Factorial(4));
imprimir(Factorial(5));
Analizando el proceso recursivo vemos en la primera llamada se tiene el valor n. La segunda llamada a si
mismohaciendon=n 1.Elprimervalordenesalmacenadoenunaestructuradepilaqueesinherentea
−
larecursio´n.Finalmentecadallamadarecursivallamaalafuncio´nfactorial,hastaquellegueauncasobase,
queestablecelaterminacio´ndelasllamadasrecursivas.
Cuandosellegaaestepuntolosvaloresintermediosseextraendelapiladerecursio´nparairproduciendoel
resultadodeseado.
Elprocesorecursivorequiereunamemoriaadicionalparaalmacenarlosresultadosintermedios,porloquees
deseableeliminarlarecursio´nyconvertirelprogramaaunprogramaiterativo,valedecir,basadoenciclos.
Enelejemplodelca´lculodelfactorialelprogramaiterativoeselalgoritmo5:

270 Cap´ıtulo13 Recursividad
Algoritmo5:Ca´lculodelfactorialiterativamente
longr=1;
for(i=(1,n])
r*=i;
returnr;
13.4.
Invertir los datos de entrada
Veamosunproblemarecursivo,quenosmostrara´ elmecanismoconelquefuncionalarecursio´n.Suponga-
mosquetenemosunarchivodetextoqueestaformadoporpalabrascadaunaenunal´ınea.Sequiereimprimir
estas palabras en orden inverso. Para resolver esto podemos guardar las palabra en una estructura de datos
quehagaeltrabajo.Porejemploenunaestructuradepila.Sinexpl´ıcitamenteutilizarningunaestructurade
datospodemosresolverelproblemautilizandolarecursio´n.
Definimoslaestructuraba´sicadeunproblemarecursivo(Algoritmo6):
Algoritmo6:Estructuraba´sicaparacomenzar
Invertir(parametros)
if((parametros=algunvalor))
//casobasequeterminalarecursio´n;
.........;
else
//casorecursivo;
.........;
Primerolospara´metros,enestecasopondremoselflujodelcualvamosaleerlosdatos.
Algoritmo7:Estructuraba´sicaconflujodelectura
Invertir(Scannerleer)
if((parametros=algunvalor))
//casobasequeterminalarecursio´n;
.........;
else
//casorecursivo;
.........;
Comoesteprogramanodevuelvenadadejamoseltipoderetornocomovoid.Luegodefinimoselcasobase
queescuandosellegaelfindelosdatosobteniendoelalgoritmo8:
Ahora procedemos con el proceso recursivo. Definimos una cadena donde leer la l´ınea de texto. Luego
llamamosalafuncio´nrecursiva.Cuandotermina,procedemosadesplegarenlapantallalosdatos(algoritmo
9).Losdatosparaprobaresta´nenelarchivodeentradaquesemuestrayelresultadosedetallaenelarchivo
desalida.

13.4 Invertirlosdatosdeentrada 271
Algoritmo8:Estructuraconcasobase
Invertir(Scannerleer)
if(esfindearchivo)
return;
else
//casorecursivo;
.........;
Algoritmo9:Programarecursivoparaimprimirunacadenaenordeninverso
Invertir(Scannerleer)
if(esfindearchivo)
return;
else
//casorecursivo;
leer(l);
invertir(leer);
imprimir(l);
Archivo:deentrada
esta
es
la
clase
de
programacion
Archivo:deSalida
programacion
de
clase
la
es
esta
En este ejemplo en cada llamada recursiva reducimos el taman˜o del problema en uno y se termina cuando
llegamosalfinaldelarchivo.
¿Dondeseguardaronlosvaloresle´ıdosparaqueelprogramaefectivamentehagalopedido?
Respuesta:Nosecreanmu´ltiplescopiasdelprograma.Losvaloresintermediosseguardanenunaestructura
dedatospilaqueluegolosdevuelveamedidaqueseterminalarecursio´n.

272 Cap´ıtulo13 Recursividad
13.5.
M´aximo comu´n divisor
Unodelosalgoritmosma´santiguosprovienedeEuclides.Estealgoritmoesparacalcularelma´ximocomu´n
divisordedosnu´merospositivos,yestadefinidoporlaecuacio´nderecurrencia13.5.1:
a sib=0
MCD(a,b)= (13.5.1)
( MCD(b,a%b) Otroscasos
Por ejemplo, el ma´ximo comu´n divisor entre 22 y 8 que escribimos como MCD(22,8) es MCD(22,8) =
MCD(8,6)=MCD(6,2)=MCD(2,0)=2.
Este proceso el el caso de que b sea mayor que 0 puede escribirse recursivamente como mostramos en el
algoritmo10,Enelcasodequea=0,elma´ximocomundivisores0.
Algoritmo10:Ca´lculorecursivodelma´ximocomu´ndivisor
MCD(a,b)
if((b=0))
returna;
else
MCD(b,a%b);
13.6.
La secuencia de Fibonacci
Cuando un problema se puede resolver expresando la solucio´n con una ecuacio´n de recurrencia, es muy
probable que se pueda mejorar su eficiencia usando te´cnicas comu´nmente utilizadas en la Programacio´n
Dina´mica.
Veamosunejemplo.LasecuenciadeFibonacciseconstruyemediantelasumadelosdoste´rminosanteriores.
Los primeros nu´meros de la secuencia son: 0,1,1,2,3,5,8,13,21,... Formalmente la expresamos con la
ecuacio´nderecurrencia:
0 sin=0
f(n)= 1 sin=1 (13.6.1)

 f(n 1)+f(n 2) enotroscasos
− −
Comoseveenladefinicio´nloscasosbase(casosqueterminanlarecursio´n)sedancuandon=0ycuando
n=1.Codificandoestasolucio´nseobtieneelalgoritmo11:
Alprobarlarecursio´nllamamosaFib(n)ysevequelosresultadossoncorrectos.Amedidaquecrecen,se
observaqueeltiempodeejecucio´nesdemasiadolargo.Lafigura13.1muestraelprocesorecursivotomando
n=5.
Como se ve en la figura 13.1 f(3) se calcula en ambos lados, f(2) se calcula 3 veces, as´ı podemos ver
que muchos valores se vuelven a calcular muchas veces. Es aqu´ı donde los principios de la programacio´n
dina´micaayudanaresolveresteproblemadetiempodeproceso.
¿Cua´ntotiempotomahallarf(n)?Comoseveenela´rbolderecursio´nencadanodoexistendoscaminos
queseabren,loquenoshacepensarquelacomplejidadesproporcionala2n.

13.6 LasecuenciadeFibonacci 273
Algoritmo11:Nu´merosdeFibonaccisolucio´nrecursiva
Fib(n);
if(n=0)
return0;
if(n=1)
return1;
return(Fib(n-1)+Fib(n-2));
5
Cálculo del Fibonacci 3
3 4
Cálculo del Fibonacci 3
2 1 3 2
1 0 2 1 1 0
1 0
Figura 13.1 ArboldelarecursionparaelFibonacci5
Parahallareltiempodeprocesoobservemoslasolucio´ndelaecuacio´nderecurrencia[GillesBrassard1996].
1 1+√5 1 √5
f(n)= [( )n ( − )n]
√5 2 − 2
dividiendof(n)conf(n 1)seobtiene:
−
f (1+√5)
n
=1,61803
f ≈ 2
n+1

274 Cap´ıtulo13 Recursividad
Esto significa que f > 1,61n, por lo que se tiene 1,61n llamadas a procedimientos, lo que nos lleva a
n
concluirqueesunalgoritmoexponencial.
13.6.1.
Recordarlosvalorescalculadosanteriormente
Cachingesunate´cnicaparaguardaryrecordarlosvalorescalculadosconanterioridadyutilizarlosposterior-
mente.Paraevitarrecalcularlosmismosvaloresrepetidamentecreamosunvectorparaalmacenarlosvalores
def(n)yacalculados(algoritmo12).
Algoritmo12:Recordandolosvalorescalculados
Fib(n);
if(f[n]=0&&n>0)
f[n]=Fib(n-1)+Fib(n-2);
returnf[n]);
Elvectorqueguardalosvalorescalculadossedenominacache.
En este problema hemos creado un vector f donde guardamos los valores anteriores. Cuando un valor
f(n) = 0 tenemos un n que no ha sido hallado con anterioridad. Los casos base f(1) = 0,f(1) = 1 se
losinicializaelmomentodedefinirelvector.
¿Cua´leslacomplejidaddeestealgoritmo?Sihacemosuna´rbolparavercomoseevalu´alarecursio´nveremos
queunavezquesetieneunvaloranteriorterminaeliminandotodaslasramasdeestevalor.Estonosdaun
tiempoproporcionalan.Estoequivaleadeciruntiempolineal.
HemosconvertidoeltiempoexponencialO(1,61n)auntiempolineal,O(n).
Elme´todogeneraldeexpl´ıcitamenteguardarlosresultadosdellamadasrecursivasparaevitarelreca´lculoes
unate´cnicadelaprogramacio´ndina´mica.Sinembargoenalgoritmoscomoquicksortnotienesentidoporque
enlasllamadassetienendiferentespara´metros.
Utilizar caching tiene sentido cuando el espacio que ocupan diferentes para´metros es pequen˜o y podemos
disponerdeespaciodealmacenamientoextra.Ennuestrocasosoloalmacenamosunenteroentre0ynpor
losquehaysoloO(n)valoresqueguardarenelcache.
Ungastolinealdememoriaesunabuenacompensacio´nparareducireltiempoexponencial.
13.6.2.
Eliminandolarecursio´n
Si analizamos el problema anterior vemos que solo es necesario sumar dos valores anteriores con lo que
podemossimplementehacerunprogramaiterativocomosemuestraenelalgoritmo13:
Algoritmo13:Recordandolosvalorescalculados
f[0]=0;
f[1]=1;
for(i=[2,n))
f[i]=f[i-1]+f[i-2];
Enesteco´digosevema´sclaramentequeO(n)=nquemuestraqueeltiempodeprocesoeslineal.

13.7 Coeficientesbinomiales 275
13.6.3.
Eliminandoelalmacenamientodelosca´lculosintermedios
Unana´lisisdetalladonosmuestraquenoesnecesarioguardartodoslosvaloresintermedios.Estoporquela
recurrencia solo depende de los dos valores anteriores. Para reducir la memoria utilizada solo es necesario
definir dos variables temporales para almacenar los valores anteriores permitiendo escribir un programa
iterativosimple(algoritmo14).
Algoritmo14:Solucio´niterativa
anterior1=1,anterior2=0,proximo=0;
for(i=(2,n])
proximo=anterior1+anterior2;
anterior2=anterior1;
anterior1=proximo;
imprimir(return(anterior2+anterior1));
Enelalgoritmo14esma´svisiblelacomplejidadlineal.Esunsolocicloquevadesde1hastanqueclaramente
tieneO(n)=n.
13.7.
Coeficientes binomiales
Loscoeficientesbinomiales[RonaldL.Graham1994]sonotroejemplodeeliminarlarecursio´nespecifican-
doelordendeevaluacio´n.Loscoeficientesbinomialessonunaformadehallarlascombinacioneseindicar
elnu´merodemanerasdeescogerkelementosdenposibilidades.Yseescribencomo:
n
k !
Por ejemplo si tenemos 3 elementos abc las formas diferentes de escoger 2 elementos son ab,ac,bc.
matema´ticamentesecalculaconlafo´rmula:
n n!
= (13.7.1)
k ! k!(n k)!
−
Calcular el factorial implica realizar n multiplicaciones. Recordemos que n! = n(n 1)(n 2)...1.
− −
Para eliminar el proceso de multiplicar, que generara´ nu´meros muy grandes y reducir el tiempo en la
multiplicacio´ndadoqueesmuchomayorqueeldelasuma,recurriremosalaecuacio´n13.7.2:
n n 1 n 1
= − + − (13.7.2)
k ! k 1 ! k !
−
Esnecesariodemostrarquelaecuacio´n13.7.2esequivalentealadefinicio´n.Demostracio´n:
(n 1)! (n 1)!
= − + −
(k 1)!(n k)! k!(n 1 k)!
− − − −
k(n 1)! (n k)(n 1)!
= − + − −
k(k 1)!(n k)! k!(n 1 k)!(n k)
− − − − −

276 Cap´ıtulo13 Recursividad
k(n 1)! (n k)(n 1)! n!
= − + − − =
k!(n k)! k!(n k)! k!(n k)!
− − −
13.7.1.
Solucio´nrecursiva
Comoyahemosconvertidoelproblemainicialaunarecursio´npodemosaplicarlosprincipiosaprendidos.
Ningunarecursio´nesta´ completasinoconocemoselcasobase.¿Cua´lescoeficientesbinomialesconocemos
n 1
sin calcularlos? Eventualmente el lado derecho nos llevara´ a − . Cua´ntas formas existen para
0 !
escoger0elementosdeunconjunto?Exactamente1elconjuntovac´ıo.
n 1
Sinoesconvincentetambie´npodemostomar − =n 1comocasobase.Elte´rminodeladerecha
1 ! −
k
llegara´ hasta =1.
k !
Para escribir un programa que resuelva el requerimiento de hallar los coeficientes binomiales, observamos
quehaydosvaloresquecambian.Estollevaadeducirqueserequiereunamatrizdedosdimensionespara
almacenaryrecordarlosvaloresanteriores.
Elalgoritmo15quemostramostieneunamatrizx[][]paraalmacenarlosca´lculosanteriores.
Algoritmo15:Ca´lculodefactoresbinomiales
CoefBin(n,k);
if(x[n][k]>0)
returnx[n][k];
if(k=0)
x[n][k]=1;
return1;
if(k=1)
x[n][k]=n;
returnn;
if(k=n)
x[n][k]=1;
return1;
x[n][k]=CoefBin(n-1,k-1)+CoefBin(n-1,k);
returnx[n][k];
13.7.2.
Eliminandolarecursio´n
Ahorapodemoseliminarlarecursio´n.Paracomenzarseinicializaunamatrizconloscasosbase.
¿Que´ muestranlascondicionesdeloscasosbase?

13.8 Recursionesquerequierentablas 277
n
0 1 2 3 4 5
m !
0 A
1 B G
2 C - H
3 D - - I
4 E - - - J
5 F - - - - K
Los valores iniciales de la A,B,C..,K son uno, y corresponden a uno de los casos base, el resto de los
valoresselosllenaconlaecuacio´n13.7.2.
n
0 1 2 3 4 5
m !
0 1
1 1 1
2 1 2 1
3 1 3 3 1
4 1 4 6 4 1
5 1 5 10 10 5 1
Elalgoritmo16permitehallartodosloscoeficientesbinomialesenformaiterativa.
Algoritmo16:Calculodefactoresbinomialesiterativamente
//Invariantecadal´ıneadebecomenzaryterminarconuno;
for(i=(0,x.length))
x[i][0]=1;
x[i][i]=1;
//Invariantecadal´ıneadebesumar2i;
for(i=(1,x.length))
for(j=(1,x.length))
x[i][j]=x[i-1][j-1]+x[i-1][j];
Unavezquesetienecalculadalamatrizxparahallarntomadosdekessuficientetomarelvalorx[n][k].
13.8.
Recursiones que requieren tablas
Dadalamatriz:
1 2 3 4 5
8 7 6 4 5
 
c= 1 10 2 3 5
 
10 20 30 2 33
 
2 3 4 1 9
 
 

278 Cap´ıtulo13 Recursividad
Analiceelproblemadehallarenformarecursivaunasubmatrizdedospordoscuyasumadeelementossea
m´ınima.
Si se esta´ en una posicio´n i,j la suma de los elementos de la sub matriz se halla con la fo´rmula: q =
c[i][j]+c[i][j+1]+c[i+1][j]+c[i+1][j+1])ylaecuacio´nderecurrenciaasociadaes:
0 sii>3
0 sij >3
f(i,j)=
 min(q,f(i+1,j),f(i,j+1)) para0 ≤i ≤4
para0 j 4
≤ ≤

Lasolucio´nrecursivadeestaecuacio´nderecurrenciarequierequeserecorratodaslasfilasycolumnas.Para
estollamaremosrecursivamentealafuncio´nincrementandolafilaylacolumna.Elalgoritmo17muestrala
solucio´n.
Algoritmo17:Solucio´nrecursiva
f(i,j)
if(i>5)
return0;
if(j >4)
return0;
q=c[i][j]+c[i][j+1]+c[i+1][j]+c[i+1][j+1];
minimo=Math.min(minimo,q,f(i+1,j),f(i,j+1));
returnminimo;
Elresultadoquedaenlavariablem´ınimoyes16,queeslamatrizdedospordoscuyasumadeelementoses
ma´spequen˜a.Esta´formadaporelementosquecomienzanenlasfilasi=1yj =donde6+5+2+3=16.
Encuantoalautilizacio´ndememoriapodemosdecirqueelprogramarecursivotienequealmacenartodos
losvaloresdei,j enlapiladerecursio´n.Porloqueenrelacio´nalespaciodememoriautilizadoesclaroque
losprogramasiterativosutilizanmenosmemoria.
13.9.
Puntos a tomar en cuenta
Larecursio´nesunate´cnicaenlacuallosme´todossellamanasimismos.
Losme´todosrecursivostienendoscasos:casobase,ycasorecursivodondesereduceeltaman˜odela
instancia.Esta informacio´n se almacena en la parte superior de una pila y estos datos son retornados
cuandoseterminalarecursio´n.
La recursio´n es muy u´til para representar mucha funciones matema´ticas. Las soluciones recursivas
generalmenteigualanconlasdefinicionesmatema´ticas.

13.10 Generacio´ndeobjetoscombinatorios 279
13.10.
Generacio´n de objetos combinatorios
13.10.1.
Generacio´ndesecuencias
Larecursio´nesunaherramientaconvenienteparaescribirprogramasquegeneranelementosdeunconjunto
finito. Por ejemplo escribir todas las secuencias de longitud n, que se componen de nu´meros 1..k. Cada
secuenciadebeimprimirseunasolavez,as´ıqueseimprimira´nkn secuencias.Porejemplosik=2yn=3se
generaranlassiguientessecuencias:
1 1 1
1 1 2
1 2 1
1 2 2
2 1 1
2 1 2
2 2 1
2 2 2
Paraconstruirunasolucio´ndefinimosunarreglodetaman˜onyelvalordekyunavariabletquecontrolaque
lleguemosaformarunasecuencia.Encadarecursio´nverificamossisehallegadoaencontrarunasolucio´n.
Esto se da cuando t = n 1. Es conveniente mantener una funcio´n separada para incorporar todos los
−
procesosnecesariosparaprocesarunasolucio´n.
Elprocedimientosemuestraenelalgoritmo18
Algoritmo18:Generarsecuencias
GenerarSecuencias()
intj;
if(esSolucion(n))
procesarSolucion();
return;
else
for(j=[1,k])
t=t+1;
a[t]=j;
GenerarSecuencias();
t=t-1;
Esteprocedimientopuedegenerarsecuenciasdeuntaman˜oarbitrario.Lasolucio´nsedacuandoelvalorde
n toma el valor correspondiente al taman˜o de la secuencia buscada. Sin embargo para generar secuencias
deuntaman˜opequen˜oesma´ssimplecodificarvariosciclosanidados.Porejemplosiqueremoscalcularlas
secuencias de taman˜o 3, cuyos valores esta´n en un vector a, se construye 3 ciclos como mostramos en el
algoritmo19.

280 Cap´ıtulo13 Recursividad
Algoritmo19:Generarsecuenciasiterativamente
a= a,b,c,d ;
{ }
n=4;
for(i=[0,n])
for(j=[0,n])
for(k=[0,n])
imprimira[i],a[j],a[k];
13.10.2.
Generacio´ndelaspermutacionesdeunasecuencia
Laspermutacionesdeunasecuenciasonn!,porejemplositenemoslasecuencia123todassuspermutaciones
son1 2 3=6yson:231,321,312,132,213,123
· ·
Sitenemosunarregloa= 1,2,3 delongitudndefinidoscomovariablesglobales,conelalgoritmo20se
{ }
hallantodaslaspermutaciones.Lacondicio´nesSolucion()ocurrecuandon = 1.Elprocesodelasolucio´n
soloconsisteenmostrarelvector.Enestealgoritmolafuncio´nswapintercambiadoselementosdelvector.
Algoritmo20:Generarlaspermutacionesdeunasecuencia
Permutar(n)
if(esSolucion(n))
procesarSolucion();
return;
for(i=[0,n))
swap(i,n-1);
Permutar(n-1);
swap(i,n-1);
En el programa de ejemplo que se muestra, se ha generado un vector, en forma automa´tica para probar el
algoritmo20.
Enmuchasocasionessequieresimplificarlaprogramacio´n.Paraunvectordetreselementosesnecesarios
realizar tres ciclos tal como se mostro´ al generar todas las secuencias. La condicio´n para generar todas las
permutacionesesquenoexistanelementosrepetidoenlasecuencia.Paraverificarquenoestamosincluyendo
elementos repetidos, es decir que un mismo elemento no se puso dos veces en la secuencia, simplemente
verificamosquelos´ındicesseandiferentes.Estonosdaelalgoritmo21.
13.10.3.
Generacio´ndetodoslossubconjuntos
Escribir un programa para hallar todos los subconjuntos. Por ejemplo tomemos el conjunto a = 1,2,3 .
{ }
Todoslossubconjuntoquepodemosconstruirson:
{1 2 3}, {1 2}, {1 3}, {2 3}, {1}, {2}, {3}, {}

13.10 Generacio´ndeobjetoscombinatorios 281
Algoritmo21:Generartodaslaspermutaciones
a= a,b,c ;
{ }
n=3;
for(i=[0,n))
for(j=[0,n))
for(k=[0,n))
if(i!=jANDi!=kANDj!=k)
//lastresvariablesdebenserdistintas;
imprimira[i],a[j],a[k];
Paragenerartodolossubconjuntoscomenzamosdefiniendounvectorbooleanodeltaman˜odelconjunto,este
vectorlohemosdenominadosconjuntos.Luegosellamaalalgoritmo22paragenerartodoslossubconjuntos.
Cuandosellamaalafuncio´nesSolucionseverificaquehemosllegadoalfinaldelvectorbooleano.Enesta
funcio´nmostramoslasolucio´nconsiderandosolamentelosvaloresqueenconjuntostenganverdadero(true).
Todos los subconjuntos de un conjunto de cardinalidad n son 2n. El algoritmo 22 genera todos los sub-
conjuntos creando un vector booleano, en el cual vamos marcando todos los elementos que estara´n en el
subconjunto.Elpara´metroposicionActualdebecomenzarencero.
Algoritmo22:Generartodoslossubconjuntos
imprimeSubconjuntos(conjuntos,posicionActual)
if(esSolucion(conjuntos,posicionActual))
procesarSolucion(conjuntos);
else
conjuntos[posicionActual]=true;
imprimeSubconjuntos(conjuntos,posicionActual+1);
conjuntos[posicionActual]=false;
imprimeSubconjuntos(conjuntos,posicionActual+1);
Una forma simple de generar todas los subconjuntos es creando un contador donde cada d´ıgito binario
representa un elemento del subconjunto. Si generamos todos los nu´meros de tres d´ıgitos binarios con un
contadorsetiene:
{111}, {110}, {101}, {100}, {011}, {010}, {001}, {000}
Silaposicio´n0correspondealprimerelemento,laposicio´n1alsegundoelemento,ylaposicio´n3altercer
elemento; al mostrar todos los elementos del conjunto inicial que corresponde a los bits del contador que
esta´nen1seobtienenlossubconjuntosbuscados.Elresultadoquecorrespondealoscontadoresanteriores
es:
{123}, {12}, {13}, {1}, {23}, {2}, {3}, {}

282 Cap´ıtulo13 Recursividad
Para esto es suficiente crear un contador y verificar cuales bits esta´n en 1. La posicio´n nos indica cual
elementopertenecealsubconjunto.Estasolucio´niterativaseveenelalgoritmo23.
Algoritmo23:Generartodoslossubconjuntositerativamente
conjunto= 1,2,3 ;
{ }
nbits=conjunto.length;
max=1<<conjunto.length;
for(inti=[0,max))
for(j=[0,nbits))
if(((i&(1<<j))>0))
imprimir(conjunto[j]);
13.10.4.
Hallartodoslossubconjuntosquesumenunvalor
En este problema nos piden hallar todos los subconjuntos que sumen un valor dado. Por ejemplo sea
a = 11,13,24,7,3,4 ynospidenhallartodoslossubconjuntosquesumenm = 31.Estossubconjuntos
{ }
son 11,13,7 , 11,13,3,4 , 24,7 , 24,3,4 .Unaposiblesolucio´nesgenerartodoslossubconjuntosy
{ } { } { } { }
alencontrarunoquesumeelvalorbuscadopresentarlasolucio´n.Esteprocesoser´ıatalcomoseexplico´ en
elprocesodegenerartodoslossubconjuntos.
Sinembargo,enmuchassolucionesyapodemossaberqueestesubconjuntonoproducira´unasolucio´n,dado
queyaexcedio´lasumama´xima,porloquenoesnecesariocontinuarconelproceso.Estosehacecontrolando
que antes de hacer una llamada recursiva el valor de la suma no exceda el valor buscado. El algoritmo
24 muestra esta estrategia. Esto puede reducir significativamente el tiempo de proceso. Este problema se
denomina subset sum y se presentara´ luego como un ejercicio de programacio´n dina´mica que provee una
solucio´nau´nma´seficiente.Enestealgoritmohayquehacernotarquesedebecomenzarconceroyimprimir.
Algoritmo24:Hallarlossubconjuntosquesumanunvalor
imprimeSubconjuntos(conjuntos,posicionActual)
if(esSolucion(conjuntos,posicionActual))
procesarSolucion(conjuntos);
else
conjuntos[posicionActual]=true;
s+=a[posicionActual];
if(s<=m)
imprimeSubconjuntos(conjuntos,posicionActual+1);
conjuntos[posicionActual]=false;
s-=a[posicionActual];
imprimeSubconjuntos(conjuntos,posicionActual+1);

13.11 Ejercicios 283
13.11.
Ejercicios
Para cada una de las recurrencias presentadas: (a) Escriba un programa que resuelva recursivamente la
ecuacio´n. (b) Escriba un programa que resuelva iterativamente la ecuacio´n. (c) Pruebe el taman˜o ma´ximo
deconjuntoquepuederesolver.
1. Escriba un programa que calcule an en un tiempo de proceso proporcional a O(logn). Considere las
siguientespropiedades:
1 sin=0
Pot(a,n)= an/2an/2 cuandonespar

 an−1a cuandonesimpar
2. Escribaunprogramaqueescribalarepresentacio´ndecimaldeunnu´mero.Paraladescomposicio´ndebe
utilizarrecursio´n.
3. Escribaunprogramaqueescribalarepresentacio´nbinariadeunnu´merode16bits.Paraladescompo-
sicio´ndebeutilizarrecursio´n.
4. Escribaunprogramarecursivoqueimprimalasumadelosd´ıgitosdeunnu´mero.
5. Escribaunprogramaparahallarf(n)
0 sin 0
f(n)= ≤
( 2 f(n 1)+f(n 2)+f(n 3)+1 otroscasos
∗ − − −
6. Sea
p= 70,55,13,2,99,2,80,80,80,80,100,19,7,5,5,5
{ }
ylasiguienteecuacio´nrecursiva:
0 sin=0
f(n)=
( max(p(n 1)+f(n 1),1+p(n)) otroscasos
− −
Halleelvalorma´ximo.
7. Sea
p= 70,55,13,2,99,2,80,80,80,80,100,19,7,5,5,5
{ }
ylasiguienteecuacio´nrecursiva:
0 sin=0
f(n)=
( max(p(i)+f(n 1),1+p(i)) para1 i n
− ≤ ≤
Halleelvalorma´ximo.
8. Sea

284 Cap´ıtulo13 Recursividad
p= 1,5,8,9,10,17,17,20,24,30
{ }
ylasiguienteecuacio´nrecursiva:
0 sin=0
f(n)=
( max(p(i)+f(n 1)) para1 i n
− ≤ ≤
Halleelvalorma´ximo.
9. ConsideremosunconjuntoAconnelementos,elnu´merototaldesubconjuntosquepodemosformares
2n.Nospreguntamos,siconstruimosconjuntoscongruposdek subconjuntosdeA,silaunio´ndelos
conjuntosconstruidos,nosdaelconjuntooriginal,excluyendoelsubconjuntovac´ıo.Adicionalmentese
quiereconocercua´ntosdeestosconjuntossepuedenformar.
Paracomprenderelproblemaconsidereelconjuntop= 1,2,3,4 todoslosconjuntosde2elementos
{ }
quepodemosformartalquelaunio´ndelosmismosdeelconjuntooriginal,estosson:
1 (1),(2,3,4)
{ }
2 (2),(1,3,4)
{ }
3 (3),(2,1,4)
{ }
4 (4),(2,3,1)
{ }
5 (1,2),(3,4)
{ }
6 (1,3),(2,4)
{ }
7 (1,4),(2,3)
{ }
La unio´n de los conjuntos (1,2,3) y(3,2) no es una solucio´n valida porque la unio´n no reproduce el
conjuntooriginal.
Estos nu´meros se denominan nu´meros de Stirling [Ronald L. Graham 1994] de segundo orden. Para
calcularS(n,k)dondekeselnu´merodeelementosopartes,seutilizalasiguienterecurrencia:
S(n,k)=S(n 1,k)+kS(n 1,k)
− −
Hayquetomarencuentaquelosl´ımitesson:S(n,1)=1,yS(n,n)=1.
10. HallarC queeselnu´merodeformasdistintasdeagruparn+1factoresmediantepare´ntesis.Paran=
n
3porejemplo,tenemoslassiguientescincoformasdistintasdeagruparloscuatrofactores:
((ab)c)d (a(bc))d (ab)(cd) a((bc)d) a(b(cd))
Los nu´meros Catalanes nos permiten hallar este resultado y son los nu´meros que esta´n asociados a la
fo´rmula
n−1
1 2n
C n = C kC n−1−k =
n+1 n !
k=0
X
Losprimerosnu´merosCatalanesson:1,1,2,5,14,42,132,429

13.12 Programasmencionadoseneltexto 285
13.12.
Programas mencionados en el texto
13.12.1.
Ca´lculodelfactorial
import java . util .Scanner;
/
∗
Autor Jorge Teran
∗
/
∗
public class CalculoFactorial
{
public static void main(String [] args)
{
System. out . println ( Factorial (5));
}
private static long Factorial ( int n)
{
if (n==0) // caso base
return 1;
return n Factorial (n 1);
∗ −
}
}
13.12.2.
Invertirunarchivodeentrada
import java . util . ;
∗
/
∗
Autor Jorge Teran
∗
/
∗
public class RecursTexto
{
public static void main(String [] args)
{
Scanner leer = new Scanner(System. in );
invertir ( leer );
}
static void invertir (Scanner leer )
{
if ( leer .hasNext())
{
String l=leer . next ();
invertir ( leer );
System. out . println (l );
}

286 Cap´ıtulo13 Recursividad
}
}
13.12.3.
Fibonaccisolucio´nrecursiva
/
∗
Solucion recursiva al problema de Fibonacci
∗
Autor Jorge Teran
∗
/
∗
public class FibRecursivo
{
public static void main(String [] args)
{
System. out . println (Fib r (45));
}
static long Fib r( int n)
{
if (n == 0)
return 0;
if (n == 1)
return 1;
return (Fib r(n 1) + Fib r(n 2));
− −
}
}
13.12.4.
Fibonaccisolucio´nconcaching
/
∗
Solucion con caching al problema de Fibonacci
∗
Autor Jorge Teran
∗
/
∗
public class FibCaching
{
static long [] f = new long[100];
public static void main(String [] args)
{
f[0] = 0;
f[1] = 1;
System. out . println (Fib c (45));
}
static long Fib c( int n)
{

13.12 Programasmencionadoseneltexto 287
if (f[n] == 0 && n > 0)
f[n] = Fib c(n 1) + Fib c(n 2);
− −
return f[n];
}
}
13.12.5.
Fibonaccisolucio´nnorecursiva
/
∗
Solucion no recursiva , al problema de Fibonacci
∗
Autor Jorge Teran
∗
/
∗
public class FiBNoRecursivo
{
static long [] f = new long[100];
public static void main(String [] args)
{
System. out . println (Fib nr (45));
}
static long Fib nr( int n)
{
f[0] = 0;
f[1] = 1;
for ( int i = 2; i <= n; i++)
f[i] = f[i 1] + f[i 2];
− −
return f[n];
}
}
13.12.6.
Fibonaccisolucio´nutilizandosolodosvariables
/
∗
Autor Jorge Teran
∗
/
∗
public class FibGuardaDos
{
public static void main(String [] args)
{
System. out . println (Fib dv (45));

288 Cap´ıtulo13 Recursividad
}
static long Fib dv( int n)
{
long back1 = 1, back2 = 0, next = 0;
for ( int i = 2; i <= n; i++)
{
next = back1 + back2;
back2 = back1;
back1 = next;
}
return (back2 + back1);
}
}
13.12.7.
Coeficientesbinomialessolucio´nrecursiva
import java . util .Arrays;
/
∗
Autor Jorge Teran
∗
/
∗
public class CoefBinomialRecursivo
{
static int n = 22;
public static void main(String [] args)
{
System. out . println (CoefBin(20, 15));
}
public static long CoefBin( int n, int k)
{
if (k == 0)
{
return 1;
}
if (k == 1)
{
return n;
}
if (k == n)
{
return 1;
}
return CoefBin(n 1, k 1) + CoefBin(n 1, k);
− − −
}
}

13.12 Programasmencionadoseneltexto 289
13.12.8.
Coeficientesbinomialesconcaching
import java . util .Arrays;
/
∗
Autor Jorge Teran
∗
/
∗
public class CoefBinomialCaching
{
static int n = 22;
static long [][] x = new long[n][n];
public static void main(String [] args)
{
System. out . println (CoefBin(20, 15));
for (long [] i : x)
System. out . println (Arrays . toString (i ));
}
public static long CoefBin( int n, int k)
{
if (x[n][k] > 0)
return x[n][k];
if (k == 0)
{
x[n][k] = 1;
return 1;
}
if (k == 1)
{
x[n][k] = n;
return n;
}
if (k == n)
{
x[n][k] = 1;
return 1;
}
x[n][k] = CoefBin(n 1, k 1) +
− −
CoefBin(n 1, k);
−
return x[n][k];
}
}
13.12.9.
Coeficientesbinomialessolucio´niterativa

290 Cap´ıtulo13 Recursividad
import java . util .Arrays;
/
∗
Autor Jorge Teran
∗
/
∗
public class CoefBinomial
{
public static void main(String [] args)
{
int [][] x = new int [6][6];
CoefBin(x);
for ( int [] i : x)
System. out . println (Arrays . toString (i ));
}
public static void CoefBin( int [][] x)
{
// Invariante cada linea debe comenzar con uno
for ( int i = 0; i < x. length ; i++)
x[i ][0] = 1;
// Invariante cada linea debe terminar con uno
for ( int i = 0; i < x. length ; i++)
x[i ][ i] = 1;
for ( int i = 1; i < x. length ; i++)
// Invariante cada linea debe sumar 2 i
∗∗
for ( int j = 1; j <= i ; j++)
x[i ][ j] = x[i 1][ j 1] + x[i 1][ j ];
− − −
}
}
13.12.10.
Recursio´nutilizandounatabla
public class RecursionTabla
{
/
∗
Autor Jorge Teran
∗
/
∗
public static int c[][] = 1,2,3,4,5 , 8,7,6,5,4 ,
{{ } { }
1,10,2,3,5 , 10,20,30,2,33 , 2,3,4,1,9 ;
{ } { } { }}
public static int minimo=Integer .MAXVALUE;
public static void main(String [] args)
{
System. out . println (f (0 ,0));

13.12 Programasmencionadoseneltexto 291
}
private static int f( int i , int j)
{
if (i>3) return 0;
{ }
if (j>3) return 0;
{ }
int q=c[i ][ j]+c[i ][ j+1]+c[i+1][j]+c[i+1][j +1];
minimo = Math.min(q, minimo);
// System. out . println (” i=”+i+” ”+”j=”+j+” ”+q);
f(i , j +1);
f(i+1,j );
return minimo;
}
}
13.12.11. Generartodaslassecuenciasde1..k
import java . util .Arrays;
import java . util .Scanner;
/
∗
Autor Jorge Teran
∗
/
∗
public class GenerarSecuencias
{
static int n=3;
static int t=0,k=2;
static int [] a=new int [n];
public static void main(String [] args)
{
t= 1;
−
generar(t );
}
private static void generar( int t)
{
int i , j ;
if (esSolucion(t ))
{
procesarSolucion ();
return ;
}
else
{
for (j=1;j<=k; j++)
{
t=t+1;
a[t]=j ;

292 Cap´ıtulo13 Recursividad
generar(t );
t=t 1;
−
}
}
}
private static void procesarSolucion ()
{
for ( int i = 0; i < n; i++)
{
System. out . print (a[i ]);
}
System. out . println (” ”);
}
public static boolean esSolucion( int posicionActual)
{
return (posicionActual == n 1 );
−
}
}
13.12.12.
Hallartodaslaspermutaciones
import java . util .Arrays;
import java . util .Scanner;
/
∗
Autor Jorge Teran
∗
/
∗
public class Permutar
{
static int n=3;
static int t=0;
static int [] a=new int [n];
public static void main(String [] args)
{
for ( int i=0;i<n; i++)
a[i]=i+1;
t=0;
permutar(n);
}
public static boolean esSolucion( int posicionActual)
{
return (posicionActual == 1);
}
private static void permutar( int n)
{
if (esSolucion(n))
{
procesarSolucion ();

13.12 Programasmencionadoseneltexto 293
return ;
}
for ( int i = 0; i < n; i++)
{
swap(i , n 1);
−
permutar( n 1);
−
swap(i , n 1);
−
}
}
private static void swap( int i , int j)
{
int temp=a[i ];
a[i]=a[j ];
a[j]=temp;
}
private static void procesarSolucion ()
{
for ( int i = 0; i < n; i++)
{
System. out . print (a[i ]);
}
System. out . println (” ”);
}
}
13.12.13.
Hallartodoslossubconjuntosrecursivamente
public class Subconjuntos
{
/ Programa para hallar todos
∗
los subconjuntos
∗
@author Jorge Teran
∗
/
∗
private static void procesarSolucion(boolean [] conjuntos)
{
System. out . print (” ”);
{
for ( int i = 0; i < conjuntos . length ; i++)
if (conjuntos[i ])
System. out . print (( i + 1) + ” ”);
System. out . println (” ”);
}
}
public static boolean esSolucion(boolean [] conjuntos ,
int posicionActual)
{
return (conjuntos . length == posicionActual );
}

294 Cap´ıtulo13 Recursividad
public static void imprimeSubconjuntos(boolean [] conjuntos ,
int posicionActual)
{
if (esSolucion(conjuntos , posicionActual ))
{
procesarSolucion(conjuntos );
else
} {
conjuntos[posicionActual] = true ;
imprimeSubconjuntos(conjuntos , posicionActual + 1);
conjuntos[posicionActual] = false ;
imprimeSubconjuntos(conjuntos , posicionActual + 1);
}
}
public static void main(String [] args)
{
boolean [] conjuntos = new boolean [3];
imprimeSubconjuntos(conjuntos , 0);
}
}
13.12.14.
Hallartodoslossubconjuntositerativamente
public class SubConj
{
/ Programa para hallar todos
∗
los subconjuntos
∗
@author Jorge Teran
∗
/
∗
public static void main(String [] args)
{
char [] conjunto = ’1’,’2’,’3’ ;
{ }
int nbits = conjunto . length ;
int max = 1 << conjunto . length ;
for( int i = 0; i < max ; i++)
{
for ( int j = 0; j<nbits ; j++)
{
if (( i & (1<<j )) >0)
System. out . print (conjunto[j]+” ”);
}
System. out . println ();
}
}
}

13.12 Programasmencionadoseneltexto 295
13.12.15.
Hallartodoslossubconjuntosquesumanunvalor
public class Subconjuntos
{
/ Programa para hallar todos
∗
los subconjuntos
∗
que suman un valor
∗
@author Jorge Teran
∗
/
∗
static int [] a= 11,13,24,7,3,4 ;
{ }
static int s=0,m=31;
private static void procesarSolucion(
boolean [] conjuntos)
{
if (s!=m)
{
return ;
}
System. out . print (” ”);
{
for ( int i = 0; i < conjuntos . length ; i++)
if (conjuntos[i ])
System. out . print (a[i] + ” ”);
System. out . println (” ”);
}
}
public static boolean esSolucion(boolean [] conjuntos ,
int posicionActual)
{
return (conjuntos . length == posicionActual );
}
public static void imprimeSubconjuntos(
boolean [] conjuntos , int posicionActual)
{
if (esSolucion(conjuntos , posicionActual ))
{
procesarSolucion(conjuntos );
else
} {
s+=a[posicionActual ];
conjuntos[posicionActual] = true ;
if (s<=m)
imprimeSubconjuntos(conjuntos , posicionActual +1);
conjuntos[posicionActual] = false ;
s =a[posicionActual ];
−
imprimeSubconjuntos(conjuntos , posicionActual +1);
}
}
public static void main(String [] args)
{

296 Cap´ıtulo13 Recursividad
boolean [] conjuntos = new boolean[a. length ];
imprimeSubconjuntos(conjuntos , 0);
}
}
13.13.
Ejercicios Resueltos
13.13.1.
Ca´lculodepotencia
/
∗
Autor Jorge Teran
∗
/
∗
public class Potencia
{
public static void main(String [] args)
{
System. out . println (Pot (2 ,8));
}
private static int Pot( int a, int n)
{
if (n == 0) return 1;
if (n %2 == 0 ) return Pot(a a,n/2);
∗
else return Pot(a,n 1) a;
− ∗
}
}
13.13.2.
Descomponerunnu´mero
/
∗
Autor Jorge Teran
∗
/
∗
public class Descomponer
{
public static void main(String [] args)
{
Imprimir(1234);
}
private static void Imprimir( int n)
{
if (n < 10) System. out . println (n);
else
{
Imprimir(n/10);
System. out . println (n%10);
}

13.13 EjerciciosResueltos 297
}
}
13.13.3.
Representacio´nbinariadeunnu´mero
public class RepBinaria
{
/
∗
Autor Jorge Teran
∗
/
∗
public static void main(String [] args)
{
Imprimir(255 ,16);
}
private static void Imprimir( int n, int l)
{
if (l == 0) return ;
else
{
Imprimir(n>>1,l 1);
−
System. out . print (n%2);
}
}
}

14
Backtracking
Podemos resolver muchos problemas utilizando te´cnicas de bu´squeda completa para llegar a la solucio´n
o´ptima, sin embargo la complejidad en tiempo puede ser muy grande. Para algunas aplicaciones puede
convenirtomaruntiempoextraparahallarlasolucio´no´ptima.Unejemploeslapruebadeprogramas,donde
sepuedeprobarlacorrectitudprobandotodaslasposiblesentradas.
Es muy importante entender cua´n grande es un millo´n. Un millo´n de permutaciones equivale a construir
todoslosarreglosdeapenas10u11objetos.Tambie´nesequivalenteaconstruirtodoslossubconjuntosde
20 elementos. Para resolver problemas con mayor nu´mero de elementos se requiere que cuidadosamente
reduzcamoselespaciodebu´squedaaloselementosquerealmenteinteresan.
Backtrackingtambie´nllamadame´tododeretrocesoovueltaatra´sesunate´cnicaparalistartodaslasposibles
solucionesparaunproblemacombinatorio.
Generalmenteseescogeunaopcio´n,yestogeneraunaseriedenuevasopciones.Paraentenderelprocesode
retrocesoconsideremoselsiguientea´rbolenelcualbuscamosunasolucio´n.
A
B C
D E F G
Buscamosunasolucio´n,ycomenzamosporlara´ızA.EnelcasoqueAnoseaunasolucio´nvamosaB.Si
noobtenemosunasolucio´npasamosaD.Encasodenoencontrarunasolucio´n,comonoesposibleseguir
avanzando,retrocedemosaB.Estosedenominabacktrack.LuegobajamosaE,sinollegamosalasolucio´n
retrocedemos hastaA.Yas´ısucesivamente continuamos hastaobtener unasolucio´n oterminarderecorrer
todoslosnodos.
Este me´todo se ha generalizado para resolver problemas de bu´squeda completa, reduciendo el espacio de
bu´squeda.
299

300 Cap´ıtulo14 Backtracking
14.1.
Problema Laberinto
Dadounlaberintoenlaformadeunamatrizdetaman˜onxn,contodossuselementosen0oen1,decimos
queel0representaunlugarseguroyel1unlugarinseguro[csgeek2016].Estosignifica,siestamosenuna
celdanopodremosseguiraotraceldaquetengaununo.
Comenzandoenlacelda(0,0),imprimauncaminoseguro,siexiste,parallegaralau´ltimacelda(n-1,n-1).
Larestriccio´nesquesolosepuedemoverunaceldaaladerechaohaciaabajo.
Dadalamatrizdesiguiente:
0 0 1 0
1 0 0 0
0 1 0 1
1 0 0 0
SiDesiraladerechayAhaciaabajo,uncaminoseguroes:(DADAAD).
14.1.1.
Solucio´n
Seconstruyelasolucio´nenunarreglobidimensionalquedenominamoscaminoenelquesecolocaun1en
lasceldasqueconstituyenlasolucio´n.
Existendosopciones:
1. Suponga que se escoge ir a la derecha y se puede ir a ese lugar porque la ubicacio´n es segura. En
este punto verificamos recursivamente si existe un camino a partir de esa celda. Si existe un camino
marcamosestaceldacon1yotravezescogemosunadelasdossoluciones.
2. Si no existe un camino entonces volvemos a la celda anterior, que fue el recorrido a la derecha para
intentarirhaciaabajo,secontinu´arecursivamenteprobaraladerechaoirhaciaabajo.
14.1.2.
Implementacio´n
SeamlamatrizdellaberintoyNeltaman˜o,construimoselme´todovalidarCeldaparaverificarsipodemos
iraunacelda.
Algoritmo25:Verificarsiesunaceldava´lida
validaCelda(m,i,j)
if(i<0 i N)
k ≥
returnfalse;
if(j <0 j N)
k ≥
returnfalse;
if(laberinto[i][j]=1)
returnfalse;
returntrue;
Este algoritmo verifica que si la celda a la que se llega esta´ dentro del laberinto y si el lugar de destino es
va´lido.Laimplementacio´ndelalgoritmo(26)conretrocesoes:

14.2 Problemadelas8reinas 301
Algoritmo26:Buscarlasolucio´n
hallaCamino(laberinto,i,j,camino)
if(i=N 1&j =N 1)
− −
camino[i][j]=1;
returntrue;
if(validaCelda(laberinto,i,j))
camino[i][j]=1;
if(hallaCamino(laberinto,i+1,j,camino))
returntrue;
if(hallaCamino(laberinto,i,j+1,camino))
returntrue;
camino[i][j]=0;
returnfalse;
returnfalse;
14.2.
Problema de las 8 reinas
El problema de las 8 reinas es un problema cla´sico backtracking [Gilles Brassard 1996]. Dado un tablero
deajedrezcon8filasy8columnas,colocamosunareinaenunaposicio´n,yqueremoscolocarlas7reinas
restantesdetalformaqueningunadeellasseamenace.
Una reina en ajedrez puede amenazar a cualquier pieza de ajedrez que se ubique en las diagonales, en la
mismacolumnayfila,comosemuestraacontinuacio´n:
1 2 3 4 5 6 7 8
1
2
3
4
տ ↑ ր
5
← ♣ →
6
ւ ↓ ց
7
8
Inicialmentepodemosplantearlasolucionescomo8tuplasx ,x ,x ,x ,x ,x ,x ,x dondecadaelemento
1 2 3 4 5 6 7 8
x eslacolumnadondeestalareinax .Eseplanteamientonosdaunespaciodebu´squedade16,777,216(88)
i i
posiblesposicionesparalasreinas.
Comocadareinapuedeamenazaratodaslasreinasqueesta´nenlamismafilaymismadiagonal,cadauna
hadesituarseenunafiladiferente.Estoreduceeltaman˜odelabu´squedaatodaslaspermutacionesde8que
es8!.

302 Cap´ıtulo14 Backtracking
14.2.1.
Solucio´n
Paraplantearunasolucio´nserepresentalas8reinasmediante unvector[1-8],teniendo encuentaquecada
´ındicedelvectorrepresentaunafilayelvalorunacolumna.
Pararesolverlosproblemasdebactrackingunate´cnicaesladeconstruirdosme´todos:unopararealizarel
backtracking, un segundo para conocer si la solucio´n hallada es una posible solucio´n va´lida adema´s de la
llamadaprincipal.Enelejemplodelas8reinascreamosprimerounme´todo(algoritmo27)queverificasila
posiblesolucio´nesva´lida.
Algoritmo27:Verificarsiesunaposiblesolucion
VerSiSolucion(col,probarFila) ;
{
for(prev=[1,col))
if(fila[prev]=probarFila (abs(fila[prev] probarFila)=abs(prev col)))
k − −
returnfalse
returntrue;
}
La condicio´n fila[prev] == probarFila verifica que no estemos en la misma fila. La condicio´n
Math.abs(fila[prev] probarFila) == Math.abs(prev col) verifica que no estemos en la misma
− −
diagonal.Serecorretodaslasfilashastalacolumnaenlaqueestamosparadeterminarsinohaceconflicto
con las reinas ya colocadas. Se devuelve verdadero si es una posible solucio´n en otros casos falso. Esto es
elprocesoquereduceelespaciodebu´squedadadoquecuandoseencuentraunaposicio´nincorrectayano
continuaconlabu´squeda.
El me´todo de backtraking consistira´ en probar todas las filas y para todas las columnas si es una posicio´n
posibleparacolocarunareina.Cuandonoencuentraunasolucio´nposibleparaunafila,buscaenlasiguiente
columna.Alretornardevuelvelosvaloresaunaposicio´nanterior.
Sepidequeseimprimantodaslassolucionesparaelcasoqueunareinaesteenunafilaycolumnaespecifica,
solo se imprimen las soluciones que contengan una reina en esta fila y columna. Para esto definimos a y b
conlosvaloresinicialesdondecolocaremosunareinayllamamosalafuncio´ndebacktrakquevaagenerar
todaslassolucionescandidatas,comosemuestraenelalgoritmo28.
Algoritmo28:Llamadaalafuncio´nderetroceso
a=0;
b=0;
backtrack(1);
El me´todo para el backtracking se muestra en el algoritmo 29. Se recorren todas las filas buscando una
columnadondecolocarlareina.Cuandosellego´ alafila8yesunaposiblesolucio´nseimprimecuandola
solucio´ncontieneunareinaenlafilaycolumnaquebuscamos.
Comoejemplosisecomienzaconunareinaenlaposicio´n3,3lassolucionesson:

14.2 Problemadelas8reinas 303
Algoritmo29:Verificarsiesunaposiblesolucion
backtrack(col) ;
{
for(probarFila=[1,8])
if(VerSiSolucion(col,probarFila))
fila[col]=probarFila;
if(col=8&fila[b]==a)
imprimirsolucio´n;
else
backtrack(col+1)
}
Soluco´n 1 2 3 4 5 6 7 8
1 2 7 3 6 8 5 1 4
2 4 7 3 8 2 5 1 6
3 7 1 3 8 6 4 2 5
4 7 5 3 1 6 8 2 4
Laubicacio´ndelasreinaseneltableroquecorrespondealaprimerasolucio´nes:
1 2 3 4 5 6 7 8
1
♣
2
♣
3
♣
4
♣
5
♣
6
♣
7
♣
8
♣

304 Cap´ıtulo14 Backtracking
14.3.
Programas mencionados en el texto
14.3.1.
Hallarelcamino
import java . util .Arrays;
import java . util .Scanner;
/
∗
Autor Jorge Teran
∗
/
∗
public class Laberinto
{
public static void main(String [] args)
{
int laberinto [][] = 0,0,1,0 ,
{{ }
1,0,0,0 ,
{ }
0,1,0,1 ,
{ }
1,0,0,0 ;
{ }}
caminoEnLaberinto( laberinto );
}
static void caminoEnLaberinto( int [][] laberinto )
{
int camino[][]=new
int [ laberinto . length ][ laberinto . length ];
int i , j ;
for (i=0;i<laberinto . length ; i++)
{
for (j=0;j<laberinto . length ; j++)
{
camino[i ][ j] = 0;
}
}
if (hallaCamino( laberinto ,0 ,0 ,camino))
{
System. out . println (”Existe un Camino”);
imprimirCamino(camino);
}
else
{
System. out . println (”No existe un camino”);
}
}
static boolean validarCelda( int [][] laberinto , int i ,
int j)
{
if (i < 0 i >= laberinto . length)
|| {
return false ;
}

14.3 Programasmencionadoseneltexto 305
if (j < 0 j >= laberinto . length)
|| {
return false ;
}
if ( laberinto [i ][ j] != 0)
{
return false ;
}
return true ;
}
static boolean hallaCamino( int [][] laberinto , int i ,
int j , int [][] camino)
{
if (( i == laberinto . length 1) &&
−
(j == laberinto . length 1))
−
if ( laberinto [i ][ j]==1) return false ; else
{
camino[i ][ j] = 1;
return true ;
}
if (validarCelda( laberinto ,i , j ))
{
camino[i ][ j] = 1;
if (hallaCamino( laberinto , i+1,j ,camino))
{
return true ;
}
if (hallaCamino( laberinto ,i , j+1,camino))
{
return true ;
}
camino[i ][ j] = 0;
return false ;
}
return false ;
}
static void imprimirCamino( int [][] camino)
{
for ( int i=0;i<camino. length ; i++)
{
for ( int j=0;j<camino. length ; j++)
{
System. out . print (camino[i ][ j]+” ”);
}
System. out . println ();
}
}
}
14.3.2.
Problemadelasreinas

306 Cap´ıtulo14 Backtracking
import java . util . ;
∗
/
∗
Autor Jorge Teran
∗
8 Reinas Problema de Ajedrez
∗
/
∗
class Reinas
{
private static int [] fila = new int [9];
private static int TC, a, b, Contador;
public static void main(String [] args)
{
Scanner sc = new Scanner(System. in );
a = sc. nextInt (); // fila
b = sc. nextInt (); // columna
for ( int i = 0; i < 9; i++)
fila [i] = 0;
Contador = 0;
System. out . printf (”SOLN COLUMNAS n”);
\
System. out . printf (” # 1 2 3 4 5 6 7 8 n n”);
\ \
backtrack (1);// generar 8! soluciones candidatas
if (TC > 0)
System. out . printf (” n”);
\
}
private static boolean verPosiblesolucion ( int col ,
int probarFila)
{
for ( int prev = 1; prev < col ; prev++)
{
// ver las reinas previamente colocadas
if ( fila [prev] == probarFila
(Math.abs( fila [prev] probarFila) ==
|| −
Math.abs(prev col )))
−
return false ; // es sol . no va´lida si comparten la misma
// fila o la misma diagonal
}
return true ;
}
private static void backtrack( int col)
{
for ( int probarFila = 1; probarFila <= 8; probarFila++)
// probamos todas las posibles filas
if ( verPosiblesolucion (col , probarFila ))
{
// si podemos colocar
// una reina en esta

14.3 Programasmencionadoseneltexto 307
// fila y columna
fila [col] = probarFila ; // Colocar la reina en esta
// fila y columna
if (col == 8 && fila [b] == a) // Es una solucion
{
// candidata & (a, b) tienen 1 reina
System. out . printf(”%2d %d”, ++Contador , fila [1]);
for ( int j = 2; j <= 8; j++)
System. out . printf (” %d”, fila [j ]);
System. out . printf (” n”);
\
else
}
backtrack(col + 1); // probar recursivamente la proxima
// columna
}
}
}

15
Un problema sencillo
15.1.
El sub vector m´aximo
Paramostrarcomounalgoritmosepuedeiroptimizandosucesivamentehastaobtenerunasolucio´neficiente
usaremoselproblemadelvectorcontiguoma´slargodenominadoalgoritmodeKadaneenhonorasuautor
JayKadanedelauniversidadCarnegieMellon[Bentley2000].
Dado un vector de nu´meros enteros encuentre la ma´xima suma de cualquier sub vector contiguo que se
encuentreenelvectordado.Porejemplosielvectorxcontiene10elementosenlaentrada(vercuadro15.1):
31 -41 59 26 -53 58 97 -93 -23 82
↑ ↑
2 6
Cuadro 15.1
El programa da como resultado la suma desde x[2]..x[6] 0 sea 187. Si todos fueran nu´meros positivos la
solucio´n es muy simple: halle la suma de todos los elementos del vector. La dificultad viene cuando hay
nu´meros positivos y negativos. Un nu´mero positivo puede compensar varios nu´meros negativos que esta´n
conanterioridad.
15.2.
Soluci´on trivial
Lasolucio´ntrivialtomatodoslosposiblessubconjuntosyhallalasumaytomaelma´ximodeestassumas.
Estoesiterarsobretodoslosparesdeenteros0 i,j byparacadaparhallalasumadesdex[i]..x[j]yva
≤ ≤
comparandoconelma´ximocadavez.Elalgoritmo30ejemplificaesto.
Algoritmo30:Hallarelsubconjuntosolucio´ntrivial
maximo=0;
for(i=0,n)
for(j=i,n)
suma=0;
for(k=i,j)
suma+=x[k];
maximo=max(maximo,suma);
ComoveestealgoritmotieneunacomplejidadO(n3).Estosignificaquesitenemosunvectorde10000(104)
elementostendra´ queiterar(1043 )veces.Uncomputadoramodernahaceaproximadamente(108)operacio-
nesenunsegundo.Loqueprobablementevaademorarestacercade104segundos.Estetiempoesclaramente
inaceptable.Sinembargo,paraunvectorpequen˜oquepodr´ıaser30elementosesunasolucio´nviable.
309

310 Cap´ıtulo15 Unproblemasencillo
15.3.
Soluci´on cuadr´atica
Analizando la solucio´n de fuerza bruta vemos que el subconjunto del cual hallamos la suma crece en un
elemento en cada iteracio´n. Por esto no es necesario volver a sumar todos los elementos. Si guardamos
la suma podemos simplemente sumar el pro´ximo elemento, sin necesidad de volver a recorrer todos los
elementos.Elalgoritmo31muestraestamejora.
Algoritmo31:Solucio´ncuadra´tica
maximo=0;
for(i=0,n)
suma=0;
for(j=i,n)
suma+=x[k];
maximo=max(maximo,suma);
EstealgoritmotieneuntiempodeprocesoproporcionalaO(n2).Conestamejorasepodra´ resolverelcaso
de un vector de 100 elementos, porque 1002 significa aproximadamente 104 operaciones que es bastante
menoralacantidaddeoperacionesqueunprocesadorpuedehacerenunsegundo.
Otraformaderesolverelproblemapuedeserutilizandounvectoracumulativo.Veaelalgoritmo32:
Algoritmo32:Solucio´ncuadra´ticaconvectoracumulado
acumulado[n];
acumulado[0]=x[0];
fori=1,ndo
acumulado[i]=acumulado[i-1]+x[i];
maximo=0;
fori=0,ndo
forj=i,ndo
suma=acumulado[j]-acumulado[i];
maximo=max(maximo,suma);
Estealgoritmotieneunacomplejidadproporcionalan+n2.Tomandolanotacio´ndeOgrandeparaelana´lisis
decomplejidadvemosqueesunalgoritmoquesiguesiendocuadra´ticoO(n2).
15.4.
Divide y vencer´as
Esposiblemejorarestaalgoritmomuchoma´s.Seconocequelamayor´ıadelosalgoritmospuedenconvertirse
den2 anlognutilizandolate´cnicadivideyvencera´s.Esteme´todoindicaquehayquedividirelvectoren
mitadesyrecursivamenteaplicarlasolucio´nacadamitad.
a b
Ahoraresolvemosrecursivamenteelproblemaenelvectorayenelbobteniendounma´ximoparaayb

15.5 Solucio´neficiente 311
m m
a b
Larespuestaescorrectasielma´ximoestaenelvectoraoenelvectorb.Hayalgunoscasosdondelasolucio´n
puedeestarenlainterseccio´ndeayb.
m
c
Estasolucio´ncomienzadividiendolosdatos,endosvectores,luegohallarelma´ximodelosvectoresydela
interseccio´n,luegolarespuestasera´ elma´ximodelostresvalores.Estollevaaescribirelalgoritmo33:
Algoritmo33:Solucio´nlogaritmica
void maxsum(l,u)
if(l>u)
return0//hayceroelementos;
if(l=u)
returnmax(0,x[l])//hayunsoloelemento;
m=(l+u)/2)//elvalordelmedio;
//hallarelmaximoquecruzaalaizquierda;
lmax=sum=0;
for(i=m;i 1;i–)
≥
sum+=x[i];
lmax=max(lmax,sum);
//hallarelmaximoquecruzaaladerecha;
rmax=sum=0;
for(i=m+1;i<l;i++)
sum+=x[i];
rmax=max(rmax,sum);
returnmax(lmax+rmax,maxsum(l,m),maxsum(m+1,u);
La llamada para hacer correr este programa seria maxsum(0,n 1). Este problema claramente es del
−
tipo 2T(n/2)+n que da una solucio´n en tiempo proporcional a nlogn. Obviamente mejor a la solucio´n
cuadra´ticaanterior.Esclaroquesieltaman˜odelvectoresdelordende108tampocosolucionara´elejercicio
entiemporazonable.
15.5.
Soluci´on eficiente
Ahorasemuestraunasolucio´nqueutilizaelalgoritmoma´ssimplequehayenproblemasconvectores.Esto
esrecorrerelvectordeprincipioafin,unavez.
Supongaqueharesueltoelproblemaparax[0...i 1].¿Comosepuedeextenderlasolucio´nparaqueincluya
−
x[i]?Utilizandounrazonamientosimilaraldedivideyvencera´s.Elma´ximoenlaposicio´nisera´lasumade
losi 1elementos(denominaremosmaximoHastaAqui)oloselementoshastalaposicio´ni(denominaremos
−
maximoFinal).
maximoHastaAqui maximoFinal

312 Cap´ıtulo15 Unproblemasencillo
Utilizandolate´cnicadeguardarlasumadeloselementosanterioresllegamosalalgoritmo34.
Algoritmo34:Solucio´nlineal
maximoHastaAqui=maximoFinal=0;
for(i=0,n)
//invariantemaximoHastaAqui,maximoFinalsoncorrectosparax[0..i-1];
maximoFinal=max(maximoFinal+x[i],0);
maximoHastaAqui=max(maximoHastaAqui,maximoFinal);
Estasolucio´nesclaramentemuchomejor,eltiempoesproporcionalaO(n).
Analizandoelprocesorealizado,destacamoslossiguientesprincipios:
Guardar un estado para evitar el reca´lculo de los valores. Esta es una forma simple de
programacio´ndina´mica.Seutilizoenlasolucio´nparaguardarvaloresynotenerquesumarlos
otravez.
Utilizarlasestructurasdedatosapropiadas.Seutilizo´ unvectorconelacumuladodelasuma
parahallarlasumadeunsubvectormuyra´pidamente.
Algoritmos de recorrido. Algunos problemas pueden resolverse extendiendo la solucio´n de
x[0...i 1]ax[0...i].
−
Acumulados.Seescribio´ unasolucio´nqueguardalasumaacumuladaenunavariable.
L´ımitesinferioresdeproceso.Elprogramadordebeconocercualessonlosl´ımitesinferiores
eneltiempodeprocesoparaunproblemadado.
15.6.
Extendiendo el problema a dos dimensiones
Ahoraconsideremoselproblemadehallarlasubmatrizquetengalasumama´xima.Porejemploveamosla
matrizsiguiente[HalimandHalim2013]:
0 2 7 0
−
9 2 6 2
a= − 
4 1 4 1
− − 
 1 8 0 2
− − 
 
La solucio´n trivial para este problema es hallar todas las sub matrices, luego la suma de cada una de ellas
parafinalmenteescogerlademenorsuma.Estopodemoshacerconseisciclos,losprimerosdosparaindicar
dondecomienzalafilaycolumnadelasubmatriz.Lossiguientesdosparaindicardondefinaliza.Luegodos
buclesparahallarlasumadelasubmatriz.Claramenteestealgoritmoproduceunasolucio´nO(n6).Eneste
ejemplolasolucio´nseformaporelrecta´nguloquecomienzaenlaposicio´n(1,0)yterminaenlaposicio´n
(3,1)conunasumade15.
Ahora,utilizandolosprincipiosdelejemploanterior,esnecesariocrearunamatrizqueacumulelosvalores
para que luego se puedan utilizar los mismos valores para hallar los valores buscados. Supongamos que

15.6 Extendiendoelproblemaadosdimensiones 313
tenemosunatablainicialyunatablaconvaloresacumuladosconlapropiedadqueunacelda(k,l)contiene
lasumadelosvaloresdelrecta´nguloformadoporve´rtices(0,0)y(k,l).Veamosunejemplo,sealatabla:
a b c d
e f g h
i j k l
m n o p
Ahorasupongaquetenemosunasubmatrizdelacualqueremoshallarlasumadesuselementos:
(i,j)
(k,l)
Lasubmatrizenlacelda(k,l)contendra´ lasumaa+b+c+e+f +g+i+j+k.Parahallarlasumade
loselementosdela´reasombreada,hayquerestaraestevalorloselementosdelrecta´ngulo(0,0),(i 1,l)
−
quesonloselementosa,b,ccuyasumaesta´ enlaposicio´n(i 1,l).
−
Tambie´n es necesario restar el recta´ngulo formado por los ve´rtices (0,0),(k,j 1), que comprende los
−
elementosa,e,iysusumaesta´ enlaposicio´n(k,j 1).Comosevelaposicio´n(0,0)hasidorestadados
−
veces.Elvalorcalculadoparaela´reasera´:
a+b+c+e+f +g+i+j+k a b c a e i= a+f +g+j+k
− − − − − − −
Para eliminar el termino a sumamos el recta´ngulo formado desde (0,0) hasta (i 1,j 1) que en el
− − −
ejemploesa.Conestainformacio´npodemosescribirelco´digoparahallarlasumadeunrecta´nguloquese
encuentraentre(i,j)y(k,l):
suma = matriz[k][l];
if (i>0) suma-= matriz[i-1][l];
if (j>0) suma-= matriz[k][j-1];
if (i>0 && j > 0) suma+= matriz[i-1][j-1];
Loquetocahacerescalcularestamatrizdevaloresacumulados:
if (i>0) suma+= matriz[i-1][j];
if (j>0) suma+= matriz[i][j-1];
if (i>0 && j > 0) suma-= matriz[i-1][j-1];

314 Cap´ıtulo15 Unproblemasencillo
Cadaceldallevalasumadelasceldasanteriores,tantodelapartesuperiorcomolaizquierda.
Dadoque,losrecta´ngulostieneunainterseccio´nenunaceldaesnecesarioquitarunelementoparaevitarla
doblesuma.Veamoselcasodelacelda(1,1).Enelejemplolacelda(0,1)tendra´lasumadea+bylacelda
(1,0)tendra´ lasumadea+e.Comoasesumo´ dosvecesesnecesariorestarestaceldaparapodereliminar
estasumaduplicada.
Como se mostro´ es posible hallar el valor ma´ximo con cuatro ciclos que representa un optimizacio´n
significativade(O(n6)aO(n4).
Tomando como entrada la matriz del ejemplo el algoritmo 35 halla la suma de la sub matriz que da suma
ma´xima.Elalgoritmoesta´ divididoendosparteshallarlasumaacumulada,yluegohallarsumama´xima.
Algoritmo35:Hallarlamatrizacumulada
//Primeroacumular;
for(0,n)
for(0,n)
if(i>0)
a[i][j]+=a[i-1][j];
if(j >0)
a[i][j]+=a[i][j-1];
//Acarestamosparaevitarquesesumedosvecescomoseexplico.;
if(i>0&&j >0)
a[i][j]-=a[i-1][j-1];
//hallarlasumama´xima;
maximo=-10000//elnu´meroma´spequen˜oqueesperamos;
maxmat=0;
for(i,n)
for(j,n)
for(k,n)
for(l,n)
maxmat=a[k][l];
if(i>0)
maxmat-=a[i-1][l];
if(j >0)
maxmat-=a[k][j-1];
if(i>0&&j >0)
maxmat+=a[i-1][j-1];
maximo=Math.max(maximo,maxmat);
imprimir(maximo);

15.7 Ejercicios 315
15.7.
Ejercicios
15.7.1.
Lamejorempresa
Problemanu´mero1288enhttps://jv.umsa.bo
Unanalistaesta´ estudiandoloscomportamientosmensualesdediversasempresasdesdeunan˜obase.Desea
averiguarlosmesescuandoalasempresaslesfuemejor,peroparaellodebeaveriguarelper´ıododetiempo
(desdequemeshastaquemes)cuandolesfuemejor.
Lasgananciasqueobtuvoesta´nexpresadascomonu´merosenteros.Sedeseaconocercualfueelper´ıodo(mes
deinicioymesdefinalizacio´n)degananciama´xima,yelnu´merodemesesquerepresentaesteper´ıodo.
Porejemplo:
Mes 0 1 2 3 4 5 6 7 8 9
Utilidad 5 -15 7 18 -10 9 10 -25 -15 20
Enesteejemploelper´ıodoqueobtuvolama´ximagananciaes:delmes2almes6conunagananciade34
DadosM datos,numeradosentreelmes0yelmesM 1.
−
Entrada
La entrada consiste de varios datos de prueba y termina cuando no hay ma´s datos. La primera l´ınea de un
casodepruebaeslacantidaddemeses(1 M 106)aevaluar.Lasiguientel´ıneatieneM nu´merosenteros
≤ ≤
separadosporunespacioconvaloresentre-100y100.
LaentradaterminacuandoM =0.
Salida
Enlasalidaescribalagananciama´xima,elmesdeinicioyfinalizacio´ndelper´ıododegananciama´xima.
Esposibledequeexistanmu´ltiplessolucioneso´ptimas,siestefueraelcaso,imprimirlaquetengaelmesde
finalizacio´nmayorysiau´nexistieraempate,imprimirlaquetengaelper´ıodoma´scorto.
Silagananciama´ximaesunnu´meronopositivo,imprimir0-1-1.
Ejemplosdeentrada Ejemplosdesalida
10 34 2 6
5 -15 7 18 -10 9 10 -25 -15 20 10 0 0
1 0 -1 -1
10
2
-15 -5
0

316 Cap´ıtulo15 Unproblemasencillo
15.7.2.
Concursodetelevisio´n
Problemanu´mero1401enhttps://jv.umsa.bo
ConlafinalidaddeatraeramayoraudienciaelcanaldeTVdesulocalidadhadecididocrearunconcursoen
elquevaregalardineroalosparticipantes.
Elconcursoconsistedeunacajarectangulardebolas,dondecadabolatieneunnu´meroenteroqueesta´ en
elrango( 100 n100).Elconcursantedebeescogerunrangodebolasdelabaseyobtieneunpremioen
− ≤
dineroequivalentealasumadetodaslasbolasdelrangoqueescogio´ ydetodaslasqueesta´nporencimade
estasbolas.
Porejemplo,sitenemosunacajaconlasbolascomosemuestraenlafigura:
Siescogedelas6columnaslasquecorrespondenalrangode1a5sellevaeldineroquecorrespondealas
columnas1,2,3,4,5haciendountotalde16pesos.
Paranoperderdineroenelconcursotepidenhallarelma´ximodedineroqueunconcursantepuedeobtener.
Entrada
Laentradaconsistedevarioscasosdeprueba.Laprimeral´ıneadecadacasodepruebatienedosnu´merosque
sonlasdimensionesdelamatrizn,m,(1 n,m 100000).Luegosiguennfilascadaunaconmnu´meros
≤ ≤
separadosporespacio.
Salida
Escribaenlasalidaelma´ximonu´merodepesosqueunconcursantepuedeganar.
Ejemplosdeentrada Ejemplosdesalida
3 6 16
5 -1 -10 4 -1 3
1 -1 17 -2 3 1
7 -1 -8 4 -1 -8
15.7.3.
Lasubmatrizma´slarga
Problemanu´mero1307:disponibleenhttps://jv.umsa.bo/

15.7 Ejercicios 317
SeaAunamatrizNxN matrizdecerosuunos.UnaSubmatrizS esunconjuntodeentradascontiguasque
formanuncuadradoorecta´ngulo.
Escriba un programa que determine el numero de elementos que tiene la sub matriz ma´s larga formada de
nu´merosunos.Lama´sgrandesignificaela´reama´sgrande.
Entrada
Laentrada comienza con unnu´mero positivoenunal´ıneaindicando elnu´merodecasosdeprueba. Luego
siguenunnu´merodefilasdelamatriz.
Lamatrizsedal´ıneaporl´ınea.Cadal´ıneaconsistedecerosyunosseparadosporunespacio.Elordendela
matriztambie´nesigualalnu´merodel´ıneasdeentrada.1 N 25.
≤ ≤
Salida
Paracadacasodeprueba,escribaenlasalidaelma´ximonu´merodeelementosdelamatrizma´slargaquese
encontro´.Lasalidadedoscasosdepruebaconsecutivosestara´ separadaporunal´ıneaenblanco.
Ejemplosdeentrada Ejemplosdesalida
1 16
8
1 0 1 1 1 0 0 0
0 0 0 1 0 1 0 0
0 0 1 1 1 0 0 0
0 0 1 1 1 0 1 0
0 0 1 1 1 1 1 1
0 1 0 1 1 1 1 0
0 1 0 1 1 1 1 0
0 0 0 1 1 1 1 0
15.7.4.
LimpiarBits
Problemanu´mero1451,disponibleenhttps://jv.umsa.bo/
Setieneunaimagenenblancoynegrorepresentadacomounamatrizdebits.dondelospuntosnegrosesta´n
representadosporununoylosblancosporuncero.
En nuestra imagen hay una serie de impurezas que representan puntos negros que no debera´n estar. El
programaquedebesrealizaresunoquepermitaeliminarlasimpurezas.
Para esto tomaremos a´reas rectangulares y las que tengan menos de una cantidad K de nu´meros unos se
debenponerencero.Valedecircambiardenegroablanco.
Porejemplo,sealaimagensiguienteconK =4:
[0, 0, 1, 1, 0, 1]
[1, 0, 1, 1, 0, 0]
[1, 1, 1, 1, 1, 1]

318 Cap´ıtulo15 Unproblemasencillo
[0, 0, 1, 1, 0, 0]
[0, 0, 0, 0, 0, 0]
[1, 1, 1, 1, 1, 1]
DadoqueK = 4hayqueponerencerotodaslassubmatricescon4omenosunos.Esteprocesonosdala
matriz.
[0, 0, 1, 1, 0, 0]
[0, 0, 1, 1, 0, 0]
[1, 1, 1, 1, 1, 1]
[0, 0, 1, 1, 0, 0]
[0, 0, 0, 0, 0, 0]
[1, 1, 1, 1, 1, 1]
Tutareaeshacerdichoprograma.
Entrada
Laprimeral´ıneacontieneelnu´merodecasosdelaimagenyelvalordeK NxM.Cadacasodeprueba
≤
comienzaconunal´ıneaquetieneeltaman˜o(2 N,M 100)delaimagen.LassiguientesN filascontiene
≤ ≤
M valoresdeunosycerosseparadosporunespacio.
Salida
EscribaenlasalidaN,M filasquerepresentanlamatrizobtenida.Escribalasfilasenunal´ınea,separando
losunoycerosporunespacio.
Ejemplosdeentrada Ejemplosdesalida
6 6 4 0 0 1 1 0 0
0 0 1 1 0 1 0 0 1 1 0 0
1 0 1 1 0 0 1 1 1 1 1 1
1 1 1 1 1 1 0 0 1 1 0 0
0 0 1 1 0 0 0 0 0 0 0 0
0 0 0 0 0 0 1 1 1 1 1 1
1 1 1 1 1 1
15.7.5.
CamposdeFootbal
Problemanu´mero1400disponibleenhttps://jv.umsa.bo
Sehadecididoconstruirmuchoscamposdedeportivossebuscana´reasplanasparaconstruircanchas.
Sedisponendefotograf´ıastomadasdesdeelaire.Cadafotograf´ıaconsistedeunamatrizcuadradade25x
25bitsdondeelnu´mero1representaunespacioplanoy0unadepresio´nomontan˜a.

15.7 Ejercicios 319
Comonosetienesuficientesrecursosecono´micosparaesteproyectosoloseconsiderara´nlosespaciosplanos.
Para determinar si se puede construir un campo de football en este espacio, se le pide hallar el a´rea plano
ma´sgrandedecadafotograf´ıa.
Entrada
La entrada consiste de varios casos de prueba. La primera l´ınea tiene el nu´mero de casos de prueba. Cada
l´ıneaconsistede24nu´merosenterosquerepresentanlafotograf´ıatomada.
Salida
Paracadacasodepruebaimprimaela´reaplanama´sgrandequeseencuentraencadafotograf´ıa.
Ejemplos de entrada
2
33554431 33554431 33554431 33554431 33554431
33554431 33554431 33554431 33554431 33554431
33554431 33554431 33554431 33554431 33554431
33554431 33554431 33554431 33554431 33554431
33554431 33554431 33554431 33554431 33554431
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 0 184 20 56
58 63 94 94 30
Ejemplos de salida
625
16

320 Cap´ıtulo15 Unproblemasencillo
15.8.
Programas mencionados en el texto
15.8.0.1. Subsumama´ximaenunvector
import java . util .Arrays;
import java . util .Scanner;
/
∗
Autor Jorge Teran
∗
/
∗
public class x
{
public static void main(String [] args)
{
int [] x = 31, 41, 59, 26, 53, 58, 97,
{ − −
93, 23, 82 ;
− − }
System. out . println (seqMax(x));
System. out . println (seqMaxMejor(x));
System. out . println (seqMaxAcum(x));
System. out . println (seqMaxLog(x, 0, x. length 1));
−
System. out . println (seqMaxLineal(x));
}
private static int seqMaxLineal( int [] x)
{
int n = x. length ;
int maximoHastaAqui = 0, maximoFinal = 0;
for ( int i = 0; i < n; i++)
{
// invariante maximoHastaAqui , maximoFinal
// son correctos para x[0.. i 1]
−
maximoFinal = Math.max(maximoFinal + x[i ] , 0);
maximoHastaAqui = Math.max(maximoHastaAqui ,
maximoFinal );
}
return maximoHastaAqui;
}
private static int seqMaxLog( int [] x, int l , int u)
{
int i , m;
{
int lmax , rmax, sum;
if (l > u) // hay cero elementos
return 0;
if (l == u) // hay un solo elemento
return Math.max(0, x[l ]);
m = (l+u) / 2; // el valor del medio
// hallar el maximo que cruza a la izquierda
lmax = sum = 0;

15.8 Programasmencionadoseneltexto 321
for (i = m; i >= l ; i )
−− {
sum += x[i ];
if (sum > lmax)
lmax = sum;
}
// hallar el maximo que cruza a la derecha
rmax = sum = 0;
for (i = m+1; i <= u; i++)
{
sum += x[i ];
if (sum > rmax)
rmax = sum;
}
return Math.max(lmax + rmax,
Math.max(seqMaxLog(x,l , m) ,
seqMaxLog(x,m+1, u)));
}
}
private static int seqMaxAcum( int [] x)
{
int n = x. length ;
int [] acumulado = new int [n];
acumulado[0] = x[0];
for ( int i = 1; i < n; i++)
acumulado[i] = acumulado[i 1] + x[i ];
−
int maximo = 0;
for ( int i = 1; i < n; i++)
{
for ( int j = i ; j < n; j++)
{
int suma = acumulado[j] acumulado[i 1];
− −
maximo = Math.max(maximo, suma);
}
}
return maximo;
}
private static int seqMaxMejor( int [] x)
{
int n = x. length ;
int maximo = 0;
for ( int i = 0; i < n; i++)
{
int suma = 0;
for ( int j = i ; j < n; j++)
{
suma += x[j ];
maximo = Math.max(maximo, suma);
}
}
return maximo;

322 Cap´ıtulo15 Unproblemasencillo
}
private static int seqMax( int [] x)
{
int n = x. length ;
int maximo = 0;
for ( int i = 0; i < n; i++)
for ( int j = i ; j < n; j++)
{
int suma = 0;
for ( int k = i ; k <= j ; k++)
suma += x[k];
maximo = Math.max(maximo, suma);
}
return maximo;
}
}
15.8.0.2. Extensionadosdimensiones
import java . util .Arrays;
/
∗
Autor Jorge Teran
∗
/
∗
public class E2d
{
public static void main(String [] args)
{
int a[][]= 0, 2, 7,0 , 9,2, 6,2 , 4,1, 4,1 ,
{{ − − } { − } {− − }
1,8,0, 2 ;
{− − }}
for ( int i = 0; i < a. length ; i++)
{
for ( int j = 0; j < a. length ; j++)
{
if (i>0) a[i ][ j]+=a[i 1][j ];
−
if (j>0) a[i ][ j]+=a[i ][j 1];
−
if (i>0 && j >0) a[i ][ j] =a[i 1][j 1];
− − −
}
}
int maximo=Integer .MINVALUE;
int maxmat=0;
for ( int i = 0; i < a. length ; i++)
{
for ( int j = 0; j < a. length ; j++)
{
for ( int k = i ; k < a. length ; k++)
{
for ( int l = j ; l < a. length ; l++)
{
maxmat=a[k][ l ];
if (i>0) maxmat =a[i 1][l ];
− −
if (j>0) maxmat =a[k][j 1];
− −
if (i>0 && j >0) maxmat+=a[i 1][j 1];
− −
maximo = Math.max(maximo, maxmat);

15.8 Programasmencionadoseneltexto 323
}
}
}
}
System. out . println (maximo);
}
}

16
Programaci´on Din´amica
16.1.
Definicio´n
El te´rmino programacio´n dina´mica viene de la teor´ıa general desarrollado por El matema´tico Richard
Bellman en 1953, para resolver problemas en sistemas de control [Aho and Ullman 1994]. Se utiliza
para optimizar problemas complejos que pueden ser discretizados y secuencializados. En el campo de la
informa´ticaseutilizageneralmenteenlaoptimizacio´ndeproblemascombinatorios.Ladefinicionquedala
wikipedia[Wikipedia2016c]dice:
Enelcampodelainforma´ticalaprogramacio´ndina´micaesunme´todoparareducireltiempodeejecucio´n
deunalgoritmomediantelautilizacio´ndesubproblemassuperpuestosysubestructuraso´ptimas.Alreferirse
a optimalidad queremos decir: a buscar alguna de las mejores soluciones entre varias alternativas posibles.
Esteprocesosevecomounasecuenciadedecisionesqueproporcionalasolucio´ncorrecta.
ElprincipiodeoptimalidaddeBellmandicequedadaunasecuenciao´ptimadedecisiones,todasubsecuencia
deellaes,asuvez,o´ptima.Lassolucionesdemuchosproblemaspuedenserexpresadasrecursivamenteen
te´rminos matema´ticos. La formas ma´s directa de resolverlos es programar recursivamente la ecuacio´n. El
tiempodeejecucio´ndelasolucio´nrecursiva,esgeneralmentedeordenexponencialyportantoimpracticable.
Laprogramacio´ndina´micasedefinecomounate´cnicaqueusualmentesebasaenunaecuacio´nderecurrencia
yalgunosestadosiniciales.Unasubsolucio´nseconstruyedelassubsolucioneshalladaspreviamente.Las
solucionesdeprogramacio´ndina´micatienenunasolucio´nconcomplejidadpolinomialqueasegurauntiempo
muchoma´sra´pidoqueotraste´cnicastalescomobacktracking,fuerzabruta,bu´squedacompleta,etc.
La programacio´n dina´mica se parece a la te´cnica de divide y vencera´s, sin embargo, la programacio´n
dina´mica crea un arreglo relacionado a soluciones de sub problemas (no necesariamente disjuntos) ma´s
simples,quesealmacenanenelarregloyluegocalculalasolucio´ndelproblemama´scomplicado.Late´cnica
divideyvencera´sparticionaelproblemaenpartesquenosesuperponenbuscandocualeslaquecontienela
solucio´n.
Lassolucionesalossubproblemaspreviamentecalculadosseguardanenunarreglo.Sedenominarecordar
elpasado,enelingle´ssedenominamemoization.Eneltextoserefieresolocomorecordar.Porestemotivo,
lassolucionesdeprogramacio´ndina´micatambie´nhasidodenominadocomoalgoritmodellenadodetablas
porAlfredV.AhoyJeffreyD.Ullman[AhoandUllman1994].
Existentrespasos[Soltys2012]quesesiguenparahallarunasolucio´ndeprogramacio´ndina´mica:
Definalaclasedesubproblemas
Escribaunaecuacio´nderecurrenciabasadaenresolvercadasubproblemaente´rminosdeun
problemama´ssimple.
Construyaelalgoritmoparacalcularlarecurrencia.
325

326 Cap´ıtulo16 Programacio´nDina´mica
El estudio de la Programacio´n Dina´mica se lo hace presentando problemas y la forma de resolucio´n. En
el texto presentaremos problemas cla´sicos su solucio´n y ejercicios similares para practicar los principios
presentados.
16.2.
La Programaci´on Din´amica y la Teor´ıa de Grafos
16.3.
Grafos
Un grafo G = (V,E) consiste de conjunto de ve´rtices, (V) tambie´n llamados nodos y un conjunto aristas
(E)quesedenominanarcos,dondecadaarcocorrespondeaunpardeve´rtices(i,v)[Dasguptaetal.2006].
Cuandolosarcosentreve´rticessonordenados,valedecirqueelarcoqueunelosve´rtices(v,w)esdiferente
alarco(w,v),elgrafosedenominagrafodirigido.Enotroscasosedenominanodirigido.Si(v,w)esun
arcoenungrafodirigido,decimosque(v,w)dejaelnodovyentraenelnodow.
Dado el grafo G = (V,E) se llama trayectoria a una sucesio´n de ve´rtices v ,v ,..,v tales que el arco
1 2 n
(v ,v )perteneceaE.Decimosquetaltrayectoriaconectaelve´rticev conelve´rticev .Denominamos
i i+1 1 n
estatrayectoriauncaminocuandoeneltrayectonosepasaporelmismove´rticedosveces.
Sedicequeelgrafoesdirigidoyac´ıclicooDAG(delingle´sDirectedAcyclicGraph),siesungrafodirigido
quenotieneciclos;estosignificaqueparacadave´rticev,nohayuncaminodirectoqueempieceytermine
env.
Ungrafodeproblemasdeprogramacio´ndina´micatieneunarcodirigido,desdeelve´rticeparaelsubproblema
x, al ve´rtice para el subproblema y, si determinar una solucio´n o´ptima para el subproblema x implica
considerardirectamenteunasolucio´no´ptimaparaelsubproblemay[ThomasH.CormenandRivest1990].El
grafoqueseconstruyeesungrafodirigidoac´ıclico.Esdirigidoporquelosarcosvienendelossubproblemas
previamenteresueltos.Sielgrafonofueraac´ıcliconoexistesolucio´n.
Cuando analizamos los problemas de programacio´n dina´mica se ve como un sub problema es parte de la
solucio´n de un problema ma´s grande, dado que, cada problema depende uno del otro. Se puede dibujar un
grafodelossubproblemasymostrarcomollevaaobtenerlasolucio´nbuscada.
16.4.
Grafo dirigido de la Secuencia de Fibonacci
Considere los nu´meros de Fibonacci cuya secuencia se forma por la recurrencia f n = f n−1 + f n−2.
Asociandoe´starecurrenciaaungrafopodemosdibujarungrafodirigido,delasiguienteforma:nombraremos
losve´rticesdelgrafo1,2,3,4...representandoelnu´merodeFibonacciquebuscamos.EltercerFibonaccise
formasumandoelsegundoconelprimero.Estoserepresentara´ condosarcos,unoquevadelFibonacci3al
Fibonacci2yotroquevadelFibonacci3al1.
Se puede demostrar que este grafo es ac´ıclico observando que todos los arcos van desde el u´ltimo ve´rtice
hacia el origen como se ve en la imagen 16.1. El orden topolo´gico de un DAG (V,E) es el orden de los
ve´ticesenV talqueparacadaarco(v ,v )queperteneceaE secumplequev <v .Paralassolucionesde
i j i j
programacio´ndina´micaseutilizaelordentopolo´gicoreversoqueesequivalentealordentopolo´gicodelgrafo
transpuesto. Esto asegura que ningu´n problema es considerado hasta que todos subproblemas que requiere
hansidoresueltos.
Lanocio´ndegrafodeFibonaccisepuedevereneltrabajodeKorenblit[KorenblitandLevit2013].Ungrafo
de Fbonacci tiene ve´rtices 1,2,3,...,n y arcos (v,v +1) para v = 1,2,...,n 1 unio´n (v,v +2) para
{ } −
v =1,2,...,n 2.
−

16.4 GrafodirigidodelaSecuenciadeFibonacci 327
1 2 3 4 5
Figura 16.1 GrafodeFibonacci
El grafo de Fibonacci tiene la representacio´n que se muestra en la imagen 16.1 y se ve que esta´ ordenado
topolo´gicamente.Pararesolverunproblemadeprogramacio´napartirdeunDAG,comenzamosdelve´rtice
delquesequierehallarelresultadoyserecorreelgrafohastallegaralorigen.
En el caso de los nu´meros de Fibonacci contamos todos los posibles caminos que existen para llegar a un
nododesdeelve´rtice1.Siconsideramosquecadave´rticeesunsubproblema,seapreciaqueparahallarel
nu´meroFinonacci5esnecesarioprimerocalcularlosnu´merospredecesoresel4yel3.
Los caminos que existen para llegar del ve´rtice 5 al ve´rtice 1 son: del ve´rtice 1 al ve´rtice 2 solo existe
un camino. Del ve´rtice 1 podemos llegar al ve´rtice 3 por dos caminos: el camino 1,2,3 y el camino 1,3.
Del ve´rtice 4 existen 3 caminos: los caminos (1,2,3,4), (1,2,4) y (1,3,4), al ve´rtice 5 llega un camino
del ve´rtice 3 a donde llegan 2 caminos uno del ve´rtice 4 de donde llegan 3 caminos haciendo un total de
5 caminos. Como se aprecia el contar el nu´mero de caminos refleja la secuencia de Fibonacci. Para hallar
todosloscaminosdeentredospuntosdeunDAG,soloesnecesariomodificarelalgoritmoderecorridode
grafosiguiendotodosloscaminos.Elprogramasiguientemuestracomocodificarestoconlosdatosdelos
ejemplosmostrados:
import java . util . ArrayList ;
import java . util .Arrays;
/
∗
Autor Jorge Teran
∗
/
∗
public class Sol
{
static ArrayList<Integer >[] lista ;
static long dp[];
static int n,v,e;
public static void main(String [] args)
{
int arcos[][]= 1 ,0 , 2 , 0 , 2,1 , 3,1 , 3,2 ,
{{ } { } { } { } { }
4,2 , 4,3 , 5,3 , 5,4 , 6,5 , 6,4 ;
{ } { } { } { } { } { }}
v=6;
e=arcos . length ;
n=v;
lista = new ArrayList[v];
dp = new long[v+1];
Arrays . fill (dp, 1);
−
for ( int j = 0; j < v; j++)
lista [j]= new ArrayList<Integer >();
int x,y;

328 Cap´ıtulo16 Programacio´nDina´mica
for( int i=0;i<e; i++)
{
x=arcos[i ][0];
y=arcos[i ][1];
lista [y].add(x);
}
for(ArrayList i : lista )
System. out . println (i );
System. out . println ();
System. out . println (solve (0));
}
static long solve( int u)
{
if (u == n)
return 1;
if (dp[u] != 1)
−
return dp[u];
long ans = 0;
for ( int i=0;i<(int ) lista [u]. size (); i++)
{
ans += solve( lista [u]. get(i ));
}
return dp[u] = ans;
}
}
16.5.
Pagar con Monedas
16.5.1.
Enunciado
Esteproblemacla´sicosehapresentadoenvarioslibrosdealgoritmos[HalimandHalim2013][GillesBras-
sard1996].Inicialmenteveremosunejemploquetieneunasolucio´nutilizandounalgoritmovoraz(greedy)
yluegopresentaremoslasolucio´ngeneral.
Supongaquevivimosenunpa´ısdondelassiguientesmonedasesta´ndisponibles:1peso(100centavos),25
centavos,10centavos,5centavosy1centavo.
Elproblemaradicaenpagaraunclienteenmonedasutilizandoelmenornu´merodemonedas.Porejemplo
siqueremospagar289centavoslamejorsolucio´nespagarcon2monedasde1peso,3monedasde25,una
de10y4deuncentavo.
Estasolucio´n que sedenomina greedy que considera primerolamoneda demayor valor para luego repetir
estohastacompletarelcambio.Enelejemploprimeroescogemosdosmonedasde100centavos,quedando
89paradarcambio.Enlasegundaiteracio´nsetomaslasmonedasde25,calculando3monedas.Enlatercera
iteracio´nescogemosunade10yfinalmente4de1.

16.5 PagarconMonedas 329
Quepasara´ silasmonedasquetenemosdisponiblesson6,4,1ydebemospagarunvalorde8?Conlaidea
greedyovorazprimeroescogemosunamonedade6yluegodosmonedasde1.conuntotalde3monedas.
Claramentesevequehayunasolucio´nmenor.Serequierensolodosde4.
Lasdenominacionesdelasmonedasafectanaltipodesolucio´nquepodemosimplementar.Acontinuacio´n
sepresentanalgunasposiblesdenominacionesdemonedas.Indiquesilasolucio´ngreedy(voraz)obtieneel
m´ınimonu´merodemonedasparadarcambio.Encasoquenohallelasolucio´ncorrectadeunejemplo.
5,4,3,2,1
{ }
13,11,7,5,3,2,1
{ }
8,6,4,2,1
{ }
16.5.2.
Solucio´nGeneral
Paraconstruirunasolucio´nalproblemaconsideremoselsiguienteejemplo:
Sean las denominaciones de las monedas 1,3,4,5 y el monto que queremos pagar con el m´ınimo de
{ }
monedas es 7. A fin de hallar el m´ınimo nu´mero de monedas, la solucio´n voraz consiste en seleccionar
inicialmentelamonedadenominacio´n5.Luegoseleccionar2monedasde1haciendountotalde3monedas.
Sinembargovemosquehayunasolucio´nqueusasolodosmonedas,lasmonedasde4y3.
Paraplantearunasolucio´nvemosquesitenemos7podemosusarunamonedade5conloquenosquedan2
porpagar,unade4restando3ounade1quedando6porpagar.Dibujandoestoenungrafoelejemplode
pagar7obtenemoslafigura16.2.
7 6 4 3 2
Figura 16.2 Grafoquerepresentalosve´rticesdespue´sdeutilizarunadelasdenominaciones.
Lo que el grafo de la figura 16.2 representa es lo que queda despue´s de utilizar una moneda de una
denominacio´n espec´ıfica. Este proceso podemos repetir para cada un de los ve´rtices obteniendo la figura
16.3.
Lasolucio´nbuscadaeselcaminom´ınimodelgrafoyseveenlafigura16.3queseobtienededosformas,
escogiendoprimerolamonedadevalor4yluegoladevalor3.Lasegundaformaesescogerlasmonedasen
ordeninverso.Estasolucio´nnoindicacualessonlasmonedasqueseutilizara´n.Paraconocerlosvaloresse
restalosve´rticesquesonpartedelcaminocr´ıtico.
Otraalternativaesetiquetarlasaristasdelgrafoconlosvaloresdelasmonedasescogidas,yelmomentode
recorrerelgraforecuperarlasetiquetasdelosarcos.Lafigura16.4muestraesaalternativa,dondelostrazos
oscurosindicancualeselcaminom´ınimo.
16.5.3.
Solucio´nbasadaenunarreglounidimensional
Despue´s de comprender el problema se plantean dos soluciones de programacio´n dina´mica para resolver
esteproblema.Unasolucio´nconsisteenconstruirunarreglobidimensionalconlasfilasparaalmacenarlas

330 Cap´ıtulo16 Programacio´nDina´mica
3
4
7 0
2 1
6 5
Figura 16.3 Grafoquerepresentalosve´rticesdespue´sdeutilizarcadaunadelasdenominaciones.
4
3 4
1
3
4
7 3 3
5 1 0
1 1
1
3 2 1 1
4
6
1 3
5
4
5
5
Figura 16.4 Grafoquerepresentalosve´rticesdespue´sdeutilizarcadaunadelasdenominaciones.
denominacionesdemonedasylascolumnasparalaslosmontosdelosquepodemosdarcambio.Lasegunda
sebasaenunvectorparaalmacenarlosimportes.
16.5.4.
Solucio´nbasadaenunarreglo
Problema:setienenmonedascondenominaciones
d= \{ d_1 < d_2 < ... < d_k\}
Setieneunmontonquehayquedarconelnu´merom´ınimodemonedas.
1. Seaelvectorcdondec[n]elm´ınimonu´merodemonedasparadarcambiodeunmonton.
2. Seaxelvalordelaprimeramonedautilizadaenlasolucio´no´ptima.
3. Entoncesc[n]=1+c(n x)
−

16.5 PagarconMonedas 331
El punto 3 lo podemos deducir viendo el grafo construido, si se esta´ en c[n] y x pertenece a la solucio´n
o´ptimadec[n x]hastac[n]existeuncamino.Elproblemaesquenoconocemoselvalordex.Lasolucio´n
−
seconstruyeprobandotodoslosvaloresdex.
0 sin=0
c[j]= min(c[n d ]+1) d d p<=d (16.5.1)
 i i i
− ∀ ∈ ∧
 j <=n
∀

Paraconstruirunalgoritmoqueresuelvaelejemplod= 1,3,4,5 yn=7,requerimosconstruirunvector
{ }
detaman˜on=7,convalorinicialen0.
Siguiendo la ecuacio´n de recurrencia 16.5.1 debemos probar para cada elemento que pertenece a d, con el
cualsehallaelelementom´ınimo.Comenzamosconelelementodelaposicio´n1,querepresentaunvalorde
n = 1elvalorm´ınimoseobtienecond = 1.Elresultadodec[n d ]+1 = c[1 1]+1 = 1.Valorque
0 i
− −
sealmacenaenlaposicio´nc[1].Sepasaaprobarparan = 2,elvalorm´ınimode(c[n d ]+1)soloseda
i
−
cond = 1ytienecomoresultado2.Noesposibleprobarvaloresmayoresded,dadoqueelresultadoes
0
negativo.Elresultadoparcialdelprocesosemuestra:
0 1 2 0 0 0 0 0
Continuandoconelprocesoelresultadofinalalquesearribaes:
0 1 2 1 1 1 2 2
Elvaloro´ptimobuscadoeselqueseencuentraenlaposicio´nc[7]queesdos,eselmismoresultadoqueel
halladocuandosecalculo´ elcaminom´ınimodelgrafoquerepresento´ elproblema.
Auncuandoelresultadoescorrectonosabemosquemonedas sedebeusar,paraestoesnecesarioguardar
losvaloresconloscualesseobtuvoelm´ınimo.Elresultadodelprocesoeselsiguiente:
0 1 1 3 4 5 1 3
Parahallarlasmonedasqueserequierencomenzamosenlaposicio´n7yvemosqueseuso´ unamonedade
valor3.Luegorecorremostresposicionesalaizquierdayhallamoselvalordelasegundamonedaquees4.
Finalmenteserecorrealaizquierda4lugaresparallegaraceroyterminarelproceso.
Pararesolverelproblemaimplementamoselalgoritmo36.
Paradeterminarlacomplejidaddelalgoritmo36,seobservaqueencadallamadadeberecorrertodoelarreglo
d,deloscortesdemonedasylacantidaddellamadasesigualalmonton.EstodaunacomplejidaddeO(xn),
dondexeseltaman˜odelvectord,esdecir,lacantidaddemonedasdiferentes,ynelmontoquequeremos
hallarconelmenornu´merodemonedas.
16.5.5.
Solucio´nbasadaenarreglobidimensional
Unaformanaturaldepensarlaprogramacio´ndina´micaescrearunatablaconloselementosqueparticipan
enelproblema.Enestecasocomotenemosmonedaseimporte,seconstruyeunamatrizc[n][p]conunafila
porcadadenominacio´nyunacolumnaporcadamontoapagardesdede0hastap.Enestamatrizc(i,j)se

332 Cap´ıtulo16 Programacio´nDina´mica
Algoritmo36:Hallarelnu´merom´ınimodemonedas,usandounarreglounidimensional
void Cambio(p)
l=0;
if(p>n)
return;
if(p=0)
c[p]=0;
return;
min=numeroGrande;
for(i=0,d.length)
if(d[i]<p)
if((c[p d[i]]+1)<min)
−
min=c[p-d[i]]+1;
l=i;
c[p]=min;
s[p]=d[l];
Cambio(p+1);
representara´elnu´merom´ınimodemonedasrequeridoparapagarunmonto(0 j p)condenominaciones
≤ ≤
(1 i n).
≤ ≤
Veamosloscasosbase:
Paratodovalordei,sirequerimospagar0larespuestaes0
Paratodovalordej sihayunamonedalarespuestaesj
NoincluirningunamonedadeltipoD(i),suponequeelvalordec(i,j)vaacoincidirconeldec(i 1,j),
−
yportantoc(i,j)=c(i 1,j).
−
Deincluirla,entonces,alincluirlamonedadeltipot(i),elnu´merodemonedasglobalcoincideconelnu´mero
o´ptimodemonedasparaunacantidad(j t(i))ma´sestamonedat(i),esdecirpodemosexpresarc(i,j),en
−
estecaso,comoc(i,j)=1+c(i,j d[i]).
−
Dadoquetenemosqueminimizarelnu´merodemonedasdebemosescoger
min(c(i 1,j),1+c(i,j d[i]))
− −
Laecuacio´n16.5.2describelarecurrenciaparaesteproblema.

16.5 PagarconMonedas 333
j sii=0
0 sij =0
c[i][j]= (16.5.2)
 c[i −1][j] sij <d[i]
min(c[i 1][j],1+c[i][j d[i]]); enotroscasos
− −
Pararesolverlarecurrenciadesarrollamoselalgoritmo,queesunasolucio´niterativaalproblema.
Algoritmo37:Hallarelnu´merom´ınimodemonedas,usandounarreglobidimensional
intc[t.length][valor+1];for(i=0,t.length)
c[i][0]=0;
for(i=0,t.length)
c[0][j]=j;
for(i=0,d.length)
for((i=0,valor])
if(j <d[i])
c[i][j]=c[i-1][j];
else
c[i][j]=min(c[i-1][j],1+c[i][j-d[i]]);
Larespuestaquedara´ enelu´ltimovalor.Conesteana´lisisseobtieneunasolucio´neficiente.Lasolucio´npor
fuerzabrutarequerir´ıahallartodaslasposiblescombinacionesdemonedasquesumenelmontosolicitado.
Este problema claramente exponencial ha sido reducido a una solucio´n polinomial, con una complejidad
igualalaanteriorsolucio´nperoconunmayoralmacenamientodememoria.
En el texto Competive Programming 3, [Halim and Halim 2013] en la pa´gina 116 se presentan varios
problemassimilaresquesugerimosqueellectortratederesolver,

334 Cap´ıtulo16 Programacio´nDina´mica
16.5.6.
Programasmencionadoseneltexto
16.5.6.1. Programaparahallarelnu´merom´ınimodemonedas,usandounarreglounidimensional
import java . util .Arrays;
/
∗
Autor Jorge Teran
∗
/
∗
public class Monedas
{
static int d[] = 1,3,4,5 ;
{ }
static int n=7;
static int c[]=new int [n+1];
static int s[] = new int [n+1];
public static void main(String [] args)
{
Change (1);
System. out . println (Arrays . toString (c));
System. out . println (Arrays . toString (s ));
}
private static void Change( int p)
{
int l=0;
if (p>n) return ;
if (p==0) c[p]=0; return ;
{ }
int min=Integer .MAXVALUE;
for( int i=0; i<d. length ; i++)
{
if (d[i]>p) break; else
if ((c[p d[i]]+1)<min)
− {
min=c[p d[i ]]+1;
−
l=i ;
}
}
c[p]=min;
s[p]=d[l ];
// System. out . println (Arrays. toString (s ));
Change(p+1);
}
}
16.5.6.2. Programaparahallarelnu´merom´ınimodemonedas,usandounarreglobidimensional

16.6 Cortedetroncos 335
import java . util .Arrays;
/
∗
Autor Jorge Teran
∗
/
∗
public class Monedas
{
public static void main(String [] args)
{
int d[] = 1,3,4,5 ;
{ }
int valor = 7;
int c[][] = new int [d. length ][ valor + 1];
for ( int i = 0; i < d. length ; i++)
c[i ][0] = 0;
for ( int j = 0; j <= valor ; j++)
c[0][ j] = j ;
for ( int i = 1; i < d. length ; i++)
{
for ( int j = 1; j <= valor ; j++)
{
if (j < d[i ])
c[i ][ j] = c[i 1][ j ];
−
else
c[i ][ j] = Math.min(c[i 1][ j ] ,
−
1 + c[i ][ j] d[i ]]);
−
}
}
System. out . println (c[d. length 1][ valor ]);
−
// for ( int [] i : c)
// System. out . println (Arrays . toString (i ));
}
}
16.6.
Corte de troncos
16.6.1.
Enunciado
Supongamos que una empresa maderera quiere cortar troncos, en taman˜os de longitud diferente [Thomas
H. Cormen and Rivest 1990]. Supongamos adema´s que conocemos el precio p para cada corte de una
i
longituddada.Porejemplo:
longitudi 1 2 3 4 5 6 7 8 9 10
preciop 1 5 8 9 10 17 17 20 24 30
i
Para comprender mejor este problema construyamos un grafo para representar el mismo. Consideremos el
mismocasotomandocomoejemplountroncodetaman˜o4quesetienequecortar.Comenzandodelnodo4,
sepuedenhaceruncortedetaman˜o4,otrodetaman˜o3,de2yfinalmentedetaman˜o1.Seconstruyeunarco
delve´rtice4alve´rtice0paraindicarqueseharealizadouncortedetaman˜o4.Paraindicarquerealizamos
uncortedetaman˜o3,colocamosunarcodelnodo4alnodo1.Comoveladiferenciaentredosnodosnosda

336 Cap´ıtulo16 Programacio´nDina´mica
eltaman˜odelcorte.Acadaarcoasociamoselprecioqueseobtieneporelcorte.Estodacomoresultadoel
grafoquesemuestraenlafigura16.5.
9
4 8
1 1
5
1
1
3 1 5 0
2
5
8
Figura 16.5 Grafoquerepresentaelcortedeuntroncodetaman˜o4
Siseanalizaelgrafosevequeelcaminoma´slargoeselquedalarespuestacorrecta.Enestecasohaciendo
doscortesdetaman˜o2conunvalorde5cadauno.
Deesteana´lisis,sedetallantodosloscortesposiblesparadeterminarcualesdanlama´ximagananciaposible:
nu´merodeCortes Taman˜odeloscortes Precio
1 4 9
2 2+2 5+5=10
3 1+3 1+8=9
4 3+1 9+1=9
5 1+1+1+1 1+1+1+1=4
6 1+1+2 1+1+5=7
7 1+2+1 1+5+1=7
8 2+1+1 5+1+1=7
Como ve el mejor precio que podemos obtener es de 10 que se obtiene cortando los troncos por la mitad
haciendodostroncosde2.Respuestaquecoincidenteconelgrafodesarrollado.
Paracortaruntroncosetienentodaslasposiblessumas(denu´merosentre0yn)cuyoresultadoseaiguala
n.Engeneraluntroncodetaman˜onsepuedecortarde2n−1 formasdistintas.Sirealizamosunprograma
quehalleestas2n−1diferentesparticioneseltiempoesproporcionala2n.Estetiempoesinaceptableparala
mayorpartedelosproblemasporloquebuscaremosunasolucio´nma´seficiente.
Sepuedepedirquelostroncossecortenenunordendeterminado.Estopuedereducirelnu´merodeformas
distintas. Sin embargo sigue siendo una solucio´n poco eficiente. Estas formas de dividir, se denominan
funcionesdeparticio´n.
Para i = 1,2,3,...,n 1 la descomposicio´n en partes la haremos utilizando la notacio´n de la suma. Por
−
ejemplouncortedelongitud7 = 2+2+3nosindicaqueuntroncodelongitud7secortoentrestroncos

16.6 Cortedetroncos 337
dosdelongitud2yunodelongitud3.Silasolucio´no´ptimacortaeltroncoenkpartes,paraalgu´n1 k n
≤ ≤
entoncesladescomposicio´no´ptimadeltroncoes:
n=i +i +i ......i
1 2 3 k
despue´sdecortareltroncoenpartesdelongitudi ,i ,....,i .Escorteproveera´ lasutilidades
1 2 k
r =p +p +p ......,p
n i1 i2 i3 ik
En forma general podemos para n 1 podemos decir que los valores r en te´rminos de los cortes ma´s
n
≥
pequen˜oses:
r
n
=max(p n,r 1+r n−1,r 2+r n−2,.....,r n−1,r 1)
Enformama´ssimplesepuedeexpresarcomo
r
n
=max(p i+r n−i)
Elprimerargumentop correspondealcasodenohacercortesyvendereltroncodelongitudneneltaman˜o
n
actual.Losotroselementoscorrespondenalma´ximore´dito,alcortarenpiezasdetaman˜oiyn ipartes,
−
para i = 1,2,3...,n 1. Como no conocemos cual i optimiza el problema debemos considerar todos los
−
valoresdeiyescogerelquemaximicelasganancias.
Vea que el problema original es de taman˜o n, resolveremos problemas del mismo tipo pero de taman˜o
menor.Unavezquehacemoslaprimeraparticio´npodemosconsideraralasdospartescomodosinstancias
independientesdelmismoproblema.Lasolucio´no´ptimasera´ elma´ximodelasdossoluciones.
Sedicequeelproblemadecortartroncosmuestraunasubestructurao´ptima:solucioneso´ptimasalproblema
incorporansolucioneso´ptimasalossubproblemasrelacionados,quesepuedenresolverenformaindepen-
diente.Expresandolasolucio´nenformarecursivapodemosverqueconsisteencortarunapiezadelongitud
ialaizquierdayn 1alladoderecho.Elcasobasesedacuandon=0elresultadoes0.
−
0 sin=0
r = (16.6.1)
n
( max(p i+r n−1) para1 i n
≤ ≤
Estoindicaquesololoquequeda,exceptuandolaprimeraparte,puedesersubdivida.Estonosdaunaversio´n
ma´ssimpledelasecuacionesanteriores.Laimplementacio´ndelasolucio´nsemuestraenelalgoritmo38.
Analicemoslacomplejidaddeestasolucio´n
Elprogramahaceniteracionesdondeserealizalallamadarecursiva.
n−1
T(n)=1+ T(i)
i=0
X

338 Cap´ıtulo16 Programacio´nDina´mica
Algoritmo38:Implementacio´ndirectadelaecuacionderecurrenciade16.6.1
int Resolver(n)
intq=0;
if(n=0)
return0;
q=nu´meroPequen˜o;
for(i=[1,n])
q=max(q,precios[i]+Resolver(n-i));
returnq;
Resolviendolarecurrenciapodemoshallarqueeltiempoasinto´ticoes2n.Elproblemaesqueestasolucio´n
esta´ hallandotodaslas2n−1formasdecortarparaescogerlaqueproporcionaelvalorma´ximo.
16.6.2.
Solucio´nutilizandoProgramacio´nDina´mica
Ahoramostraremoscomoconvertiresteproblemaenunalgoritmoeficienteutilizandolosprincipiosquese
vio´ sobrelaprogramacio´ndina´mica.
El me´todo de la programacio´n dina´mica funciona como sigue. Habiendo observado que una solucio´n
recursiva es ineficiente porque resuelve un mismo subproblema repetidamente, arreglamos para que se
resuelva una sola vez, guardando su solucio´n. Si nos referimos a este subproblema posteriormente, solo
tomamos la solucio´n en lugar de recalcularla. La programacio´n dina´mica utiliza memoria adicional para
ahorrar tiempo de reca´lculo. Con esta te´cnica una solucio´n con tiempo de ejecucio´n exponencial puede
convertirse en tiempo de ejecucio´n polinomial. El tiempo de ejecucio´n es polinomial cuando cada uno de
lossubproblemasespolinomialenlaentradaypuederesolverseentiempopolinomial.
Existendosme´todosdeprogramacio´ndina´mica,queseexplicara´nconesteejemplo.
El primer me´todo es del tipo top-down recordando las soluciones anteriores. En este me´todo escribimos
lasolucio´nenformarecursivayluegolamodificamosparaguardarlosresultadosdecadasubproblema.El
procedimientorevisasitieneunresultadoparaestesubproblemaencuyocasodalarespuestainmediatamente
ahorrandoca´lculosfuturos.Sinoconoceelresultadoentoncesprocededelaformanormal.Decimosqueel
procedimientorecursivorecuerdaqueresultadoshacalculadopreviamente.
El segundo me´todo el botton-up. Este me´todo depende de alguna nocio´n natural del taman˜o de un subpro-
blema.Estoes,resolverunsubproblemaenbasederesolverlossubproblemasma´spequen˜os.Seordenanlos
subproblemasportaman˜oysecomienzaaresolverdesdeelma´spequen˜o.Cuandoencontramosunsubpro-
blemaseresuelveunasolavez,dadoqueyaseresolvierontodoslosproblemasquesonprerequisito.
Los dos me´todos se ejecutan en tiempos similares, excepto que el recursivo tiene una constante de tiempo
mayordebidoalarecursio´n.Acontinuacio´nsemuestracomoseconstruyenlassolucionesutilizandoestos
me´todos.

16.6 Cortedetroncos 339
16.6.3.
Solucio´ntop-downrecordandosolucionesanteriores
Analicemoselprogramarecursivo.Sevequecuandon=0elresultadoescero.Esteeselcasoquehaceque
larecursio´ntermine.Paraalmacenarlosvaloresanterioressedefineunvectorquedenominamosmemoria
enelquevamosalmacenandotodoslosvaloresyacalculados.
Larecursio´nterminacuandoexisteunvaloryacalculadoestoesmemoria[n] 0.Enotroscasossecontinua
≥
como en el programa recursivo. Antes de devolver el resultado se lo guarda en el vector de resultados ya
calculados.Laimplementacio´ndelasolucio´ndaelalgoritmo39.
Algoritmo 39: Implementacio´n recordando soluciones anteriores de la ecuacion de recurrencia de
16.6.1
int Resolver(n)
if(memoria[n] 0)
≥
returnmemoria[n];
if(n=0)
q=0;
else
q=nu´meroPequen˜o;
for(i=[1,n])
q=max(q,precios[i]+Resolver(n-i));
memoria[n]=q;
returnmemoria[n];
16.6.4.
Solucio´nbottom-up
Paraestasolucio´nesnecesarioprimeroresolverunsubproblemadetaman˜oima´spequen˜oqueunproblema
de taman˜o j. En esta solucio´n se utiliza el arreglo memoria para guardar los resultados de subproblemas
anteriores.Comienzainicializandoelvalorr[0]encero,dadoqueestecortenodaningunautilidad.Luego
resuelveelproblemaparataman˜os1,,2,3,...,n,incrementandoeltaman˜ocadavez.
La complejidad es proporcional a n2, y es fa´cil de ver dado que tiene dos ciclos anidados. En la solucio´n
recursivanoseveclaramentequesucomplejidadesproporcionalan2debidoaqueretornanlosvaloresque
yaesta´ncalculados.
Laimplementacio´ndelasolucio´nbottom-upeselalgoritmo40.
16.6.5.
Reconstruyendolasolucio´n
No solo es suficiente conocer cual es la utilidad ma´xima sino tambie´n queremos conocer el detalle de los
cortes.Paraestosehacenecesarioguardarlossub´ındicesdelassubsolucioneso´ptimas.
Paraestocreamosunvectorsenelcualguardamosel´ındicedecadasolucio´no´ptima.Luegoenunproceso
dequepartedelu´ltimovalorpodemosirhallandolosvaloresquenosllevaronalresultado.
Volvamosalejemplo,losvaloresdelvectormemoriayelvectorsparan=10son:

340 Cap´ıtulo16 Programacio´nDina´mica
Algoritmo40:Solucio´nbottomupalaecuacio´nrecurrencia16.5
int Resolver(p)
for(j =[1,n])
min=nu´meroPequen˜o;
for(1=[1,j])
q=Math.max(q,precios[i]+memoria[j-i])
memoria[j]=q;
returnmemoria[n];
longitudi 0 1 2 3 4 5 6 7 8 9 10
preciop 0 1 5 8 9 10 17 17 20 24 30
i
memoria[i] 0 1 5 8 10 13 17 18 22 25 30
s[i] 0 1 2 3 2 2 6 1 2 3 10
Parareconstruirlasecuenciadecortescomenzamosdelu´ltimovalorqueesta´enlasolucio´ndecorteso´ptimos.
Seimprimeestecorteyserestaeltaman˜ocortadoparaobtenerelsiguientecorteo´ptimo.
Considerandoelejemplodecortaruntroncodetaman˜o4,vemosenelvectormemoria[4]setieneelvalor
de10que eselvalor ma´ximo. Enlareconstruccio´n tomamos s[4] que tieneelvalor de2indicando quese
uso´ un corte de taman˜o 2. Restando este taman˜o de corte llegamos a S[2] = 2 que indica que se corto´ un
troncodetaman˜o2.Luegosellegaaceroyterminaelproceso.
Laimplementacio´ndelasolucio´neselalgoritmo41.
Algoritmo41:Recostruyendolasolucio´ndelaecuacio´nrecurrencia16.5
int Resolver(p)
while(n>0)
print(”Taman˜o-s[n]+”de-precios[s[n]]+”,”);
n=n-s[n];

16.6 Cortedetroncos 341
16.6.6.
Programasmencionadoseneltexto
16.6.6.1. Solucio´nrecursivaalproblemacortartroncos
/
∗
Solucion recursiva al problema de cortar troncos
∗
Autor Jorge Teran
∗
/
∗
public class TroncosRecursivo
{
// static int [] longitud =
// 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ;
{ }
static int [] precios =
0, 1, 5, 8, 9, 10, 17, 17, 20, 24, 30 ;
{ }
public static void main(String [] args)
{
System. out . println (Resolver (4)); // debe ser 10
System. out . println (Resolver (8)); // debe ser 22
}
static int Resolver( int n)
{
if (n == 0)
return 0;
int q = Integer .MINVALUE;
for ( int i = 1; i <=n; i++)
{
q = Math.max(q, precios[i] + Resolver(n i ));
−
}
return q;
}
}
16.6.6.2. Solucio´nconcachingalproblemacortartroncos
import java . util .Arrays;
/
∗
Solucion con caching al problema de cortar troncos
∗
Autor Jorge Teran
∗
/
∗
public class TroncosMemoria
{

342 Cap´ıtulo16 Programacio´nDina´mica
/
∗
Autor Jorge Teran
∗
/
∗
// static int [] longitud =
// 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ;
{ }
static int [] precios =
0, 1, 5, 8, 9, 10, 17, 17, 20, 24, 30 ;
{ }
static int lt = precios . length ;
static int [] memoria = new int [ lt ];
public static void main(String [] args)
{
for ( int i = 0; i < lt ; i++)
memoria[i] = Integer .MIN VALUE;
System. out . println (Resolver (4)); // debe ser 10
System. out . println (Resolver (8)); // debe ser 22
}
static int Resolver( int n)
{
if (memoria[n] >= 0)
return memoria[n];
int q = 0;
if (n == 0)
q = 0;
else
{
q = Integer .MINVALUE;
for ( int i = 1; i <= n; i++)
{
q = Math.max(q, precios[i] + Resolver(n i ));
−
}
}
memoria[n] = q;
// System. out . println (Arrays . toString (memoria));
return memoria[n];
}
}
16.6.6.3. Solucio´nnorecursivaalproblemacortartroncos
import java . util .Arrays;
/
∗
Solucion no recursiva al problema de cortar troncos
∗
Autor Jorge Teran
∗

16.6 Cortedetroncos 343
/
∗
public class TroncosBottomUp
{
// static int [] longitud =
// 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ;
{ }
static int [] precios =
0,1, 5, 8, 9, 10, 17, 17, 20, 24, 30 ;
{ }
static int lt = precios . length ;
static int [] memoria = new int [ lt ];
public static void main(String [] args)
{
System. out . println (Resolver (4)); // debe ser 10
memoria = new int [ lt ];
System. out . println (Resolver (8)); // debe ser 22
}
static int Resolver( int n)
{
for ( int j = 1; j <= n; j++)
{
int q = Integer .MIN VALUE;
for ( int i = 1; i <= j ; i++)
{
q = Math.max(q, precios[i] + memoria[j i ]);
−
}
memoria[j] = q;
}
// System. out . println (Arrays . toString (memoria));
return memoria[n];
}
}
16.6.6.4. Reconstruccio´ndelproblemacortartroncos
import java . util .Arrays;
/
∗
Recontruyendo la solucion problema de cortar troncos
∗
Autor Jorge Teran
∗
/
∗
public class TroncosReconstruir
{
// static int [] longitud =
// 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ;
{ }
static int [] precios =
0,1, 5, 8, 9, 10, 17, 17, 20, 24, 30 ;
{ }

344 Cap´ıtulo16 Programacio´nDina´mica
static int lt = precios . length ;
static int [] memoria = new int [ lt ];
static int [] s = new int [ lt ];
public static void main(String [] args)
{
System. out . println (Resolver (4)); // debe ser 10
Reconstruir (4);
memoria = new int [ lt ];
s= new int [ lt ];
System. out . println (Resolver (8)); // debe ser 22
Reconstruir (8);
memoria = new int [ lt ];
s = new int [ lt ];
System. out . println (Resolver (10)); // debe ser 30
Reconstruir (10);
}
static int Resolver( int n)
{
int ind=0;
for ( int j = 1; j <= n; j++)
{
int q = Integer .MIN VALUE;
for ( int i = 1; i <= j ; i++)
{
if (q < precios[i] + memoria[j i ])
− {
q = precios[i] + memoria[j i ];
−
ind = i ;
}
}
memoria[j] = q;
s[j]=ind;
}
System. out . println (Arrays . toString (precios ));
System. out . println (Arrays . toString (memoria));
System. out . println (Arrays . toString (s ));
return memoria[n];
}
static void Reconstruir( int n)
{
System. out . println (”Reconstruyendo ”+n);
while (n > 0)
{
System. out . print (1 + ” de ”+ precios[s[n]]+” , ”);
n = n s[n];
−
}
System. out . println ();
}

16.7 Distanciadeedicio´n 345
16.7.
Distancia de edici´on
16.7.1.
Enunciado
Se llama Distancia de Levenshtein o Distancia de edicio´n al nu´mero m´ınimo de operaciones requeridas
para transformar una cadena en otra. Se entiende por operacio´n una insercio´n, eliminacio´n o substitucio´n
de un caracter [Wikipedia 2016a]. Esta distancia recibe ese nombre en honor al cient´ıfico ruso Vladimir
Levenshtein, quien se ocupara de esta distancia en 1965. Es u´til en programas relacionados al genoma
humano, plagio, correccio´n de ortograf´ıa, etc.. Este tema se ha tratado en mu´ltiples textos de [Miguel
A.Revilla2003][Dasguptaetal.2006][ThomasH.CormenandRivest1990]paramostrardiferentesformas
deafrontarproblemasdeprogramacio´ndina´mica.
Veamosalgunosejemplosdetransformaciones:
llamas --> llama (eliminar la ’s’ al final)
vasta --> basta (remplazar de ’v’ por ’b’)
echo --> hecho (insertar la ’h’ al principio)
Eneldesarrolloseutilizaelejemplodecambiaraprecio >auspiciodondelacadenat=aprecioyla
−−
cadenas=auspicio.
aprecio --> auspicio
aprecio --> auspicio (remplazar a por a)
aprecio --> auprecio (insertar u)
aprecio --> ausprecio (insertar s)
ausprecio --> auspecio (eliminar la r)
auspecio --> auspicio ( cambiar la e por i)
auspecio --> auspicio ( cambiar la c por c)
auspecio --> auspicio ( cambiar la i por i)
auspecio --> auspicio ( cambiar la o por o)
Paraencontrarcoincidenciasaproximadasenunacadenahayque,primerodefinirunafuncio´ndecostoque
nos diga la distancia entre dos cadenas. Minimizar la distancia, tambie´n minimiza el costo de los cambios
paraconvertirunacadenaenotra.
Definamoslassiguientesoperaciones:
Remplazoconsisteencambiarunu´nicocaracterdelpatro´nsauncaracterdiferenteeneltextot.
Insercio´nconsisteeninsertarunu´nicocara´cterenelpatro´nsparaayudarloacoincidirconeltextot.
Eliminacio´nconsisteeneliminarunu´nicocaracterenelpatro´nsparaayudarloacoincidirconeltexto
t.
Paraconseguirquelasemejanzadecadenasseaunapreguntaconsentido,esnecesarioquefijemoselcosto
de cada una de estas operaciones de transformacio´n. El costo de insertar o borrar sera 1, podemos darnos
cuentaqueelcostoderemplazares0cuandosonigualesporquenoesnecesariohacernada,1enotroscasos
porqueremplazamosuncaracter.

346 Cap´ıtulo16 Programacio´nDina´mica
Loscasosbase(triviales)ocurrenenlosextremos.Cuantotenemos0caracteresenunadelasdoscadenasse
tienequeinsertartodosloscaracteresdelaotra.Yenelotrosentidosera´ exactamenteigual.
Sean las cadenas s,t donde i,j nos permiten recorrer los caracteres de las cadenas s,t respectivamente.
Cuando dos caracteres igualan hay que recorrer el caracter siguiente en cada una de las cadenas, esto
representa sumar uno a los ´ındices i y j. En el caso de insertar un caracter en la cadena s implica que
enlacadena hayquerecorreruncaracteraladerecha,valedecirsumar1al´ındicej.Enelcasodeborrar
uncaracterenlacadenat,sedebeconsiderarsoloelsiguientecaracterdelacadenat,queesequivalentea
incrementarel´ındicei.
Conestainformacio´npodemosplantearlaecuacio´nderecurrencia:
j sii=0
i sij=0

D(i,j)=
minimo

( DD (( i,i j−1, 1j )) ++ cc oo ss toto inb so er rr ta ar
r
(16.7.1)
−
 D(i 1,j 1)+ costoremplazar
El algoritmo 42 es una
imp lementacio´ndirecta−
de
la−
ecuacio´n de recurrencia, donde los costos han sido
remplazadosporunvalorconstante.Enuncasoma´sgeneralsepuedeescribirunme´todoquecalculecada
unodeestoscostos.
Algoritmo42:Algoritmoqueimplementedelaecuacionderecurrenciade16.7.1
int DistEd(n)
remplazo=0,insertar=0,borrar=0;
if(i==0)
returnj;
if(j ==0)
returni;
if(s(i)==t(j))
remplazo=DistEd(i-1,j-1)+0;
else
remplazo=DistEd(i-1,j-1)+1;
insertar=DistEd(i,j-1)+1;
borrar=DistEd(i-1,j)+1;
returnmin(empareja,min(insertar,borrar));;
Comoseapreciaenelalgoritmo42presentadoexistentresramificacionesrecursivasparaobtenerunvalor.
Estorepresentauntiempodeprocesoproporcionala3n,quecomosedijoesuntiempoinaceptable.Adema´s
que los valores se calculan mu´ltiples veces. Siendo un algoritmo con un tiempo de proceso claramente
exponencial ya tenemos la respuesta. Hay que aplicar los principios de la programacio´n dina´mica para
obtenerunasolucio´nentiempoeficiente.
Aplicando los conceptos de programacio´n dina´mica reduciremos la complejidad a O(n2). La solucio´n
recursiva presentada es claramente una estrategia top down, dado que el algoritmo recorre las cadenas del
u´ltimocaracteralprimero.

16.7 Distanciadeedicio´n 347
Se presenta una solucio´n bottom up comenzado del principio de la cadena para llegar al final. Para esto se
requiereunamatrizquealmacenalosvaloresdejandolarespuestaenelu´ltimovalor.
16.7.2.
Solucio´nconProgramacio´nDina´mica
Paraimplementarunasolucio´nhayqueplantearelprincipiodeoptimalidad,estoesta´descritoenlaecuacio´n
derecurrencia16.7.1.
Lascondicionesinicialesdeesteproblemason:
Lasfilasycolumnasdelamatrizrepresentancadauna,unacadena.
Insertaricaracterescuestai
borraricaracterescuestai
Ahora solo hay que recorrer la matriz de la programacio´n dina´mica hallando los costos intermedios, para
obtenerelalgoritmo43.
Algoritmo43:Algoritmoqueimplementedelaecuacionderecurrenciade16.7.1iterativamente
int DistEd(n)
remplazo=0,insertar=0,borrar=0;
for([i=0,s.length()))
m[0][i]=i;
for([i=0,t.length()))
m[i][0]=i;
for([i=0,s.length()))
for([j =0,t.length()))
if(s(i)==t(j))
remplazo=m[i-1][j-1]+0;
else
remplazo=m[i-1][j-1]+1;
insertar=m[i][j-1]+1;
borrar=m[i-1][j]+1;
m[i][j]=min(empareja,min(insertar,borrar));
return(m[s.length()-1][t.length()-1]);
¿Do´ndeesta´lasolucio´n?.Comoelprocesosehizocomenzandodelaprimeraposicio´nlasolucio´nesta´enla
u´ltimaposicio´nqueesm[s.length() 1][t.length() 1].
− −
Analizando el algoritmo vemos dos ciclos anidados, por lo que, queda claro que el algoritmo 43 toma un
tiempoproporcionalaO(n2).
Luego de la ejecucio´n del algoritmo 43 la matriz de programacio´n dina´mica resultante se muestra a
continuacio´n:
a u s p i c i o
a 0 1 2 3 4 5 6 7

348 Cap´ıtulo16 Programacio´nDina´mica
p 1 1 2 2 3 4 5 6
r 2 2 2 3 3 4 5 6
e 3 3 3 3 4 4 5 6
c 4 4 4 4 4 4 5 6
i 5 5 5 5 4 5 4 5
o 6 6 6 6 5 5 5 4
La u´ltima casilla muestra que el m´ınimo nu´mero de operaciones de edicio´n para transformar aprecio a
auspicioesde4.Comopuedeapreciarencadaunadelasceldassehaalmacenadoelvalorma´spequen˜oque
puedeobtenersealrealizarunatransformacio´n,despue´sanalizarlastresceltasanteriores.
16.7.3.
Elgrafoquerepresentaladistanciadeedicio´n
ConlafinalidaddeconstruirunDAG,seintroduceunarcoentrecadadosconfiguraciones.Siunaconfigura-
cio´nsecalculadeotraconfiguracio´ncolocamosunprecioadicionalrepresentamoversedeunaconfiguracio´n
aotra.Deestaformatenemosenladistanciadeedicio´ntenemosarcosquevandesdeelve´rtice(i,j)alve´rti-
ce (i,j 1) y al ve´rtice (i 1,j) ambos con un costo de 1. Adema´s existe otro arco del ve´rtice (i,j) al
− −
ve´rtice(i 1,j 1)conuncostode0sis(i)=t(j)y1enotroscasos.
− −
Enelgraforesultantehayquehallarelcaminoma´scortoentre(0,0)y(m,m).EstegrafoesunDAG(grafo
dirigidoac´ıclico),queenesteproblematieneuntaman˜oden mdondenymsonlostaman˜osdelasdos
∗
cadenas.Lamatrizdeadyacenciaquequeseconstruyeconlosdatosdelejemploes:
a u s p i c i o
a 0 1 1 1 1 1 1 0
→ → ց
p 1 1 1 0 1 1 1 1
ց
r 1 1 1 1 1 1 1 1
↓
e 1 1 1 1 1 1 1 1
ց
c 1 1 1 1 1 0 1 1
ց
i 1 1 1 1 1 1 0 1
ց
o 1 1 1 1 1 1 1 0
Lasflechasaladerecharepresentanunainsercio´n,haciaabajoborraruncaracter,yendiagonalunremplazo.
Comosevee´sterecorridoproporcionaelcaminom´ınimo.
El tiempo de proceso para estas soluciones es proporcional a O(nm), donde m y n son las longitudes de
lascadenas.Lamatrizdeprogramacio´ndina´micatambie´nrequiereelmismoespaciodealmacenamientoal
igualquelasolucio´nutilizandounDAG.
16.7.4.
Reconstruirlasaccionesrealizadas
Nosoloqueremoshallarelvalorm´ınimo,tambie´nqueremosconocertodaslasoperacionesnecesariaspara
hallare´stevalor.Parareconstruirelcaminorecorridoesnecesariorecordardequeoperacio´nllegamosala
que estamos buscando. Es posible crear otro arreglo donde guardemos estos valores o con un me´todo ma´s
general,comodescribeSkenia[MiguelA.Revilla2003],quepuedeaplicarseadiversostiposdeproblemas,
enelcualsecreaunaclaseparparaalmacenarelcostoyelpadredecadaunadelasceldasseleccionadas.
Denominamospadrealsolucio´ndelsubproblemaanterior.

16.7 Distanciadeedicio´n 349
static class Par {
int costo, padre;
}
Corregimos el programa para que almacene en el atributo costo los valores del costo, y el en el atributo
padreunidentificadorparasabercualfuesuantecesor.Ae´steidentificadordaremoslossiguientesvalores
EMPAREJA=0,INSERTAR =1,BORRAR =2ELmomentoderealizarelprocesoguardaremos
enelatributopadresielprocesoparallegaraestaceldafuedeemparejar,insertaroborrar.
Ahorapodemosreconstruirladistanciadeedicio´nrecursivamente.Elcasobaseesta´enlaposicio´n(0,0)que
tieneelvalor 1.Comenzamoslareconstruccio´ndesdeelu´ltimovalor,volviendoaversiempareja,sihay
−
queborrar,oinsertar.
Algoritmo44:Algoritmoparareconstruirlasecuenciadecambiosenladistanciadeedicio´n
reconstruirCamino(i,j)
remplazo=0,insertar=0,borrar=0;
if(j == 1)
−
return;
if(i== 1)
−
return;
if(m[i][j].padre== 1)
−
return;
if(m[i][j].padre==EMPAREJA)
reconstruirCamino(i-1,j-1);
if(s(i)==t(j))
print(”SinCambios”);
else
print(Remplazo”);
return;
if(m[i][j].padre==INSERTAR)
reconstruirCamino(i,j-1);
print(¨Insertar”);
return;
if(m[i][j].padre==BORRAR)
reconstruirCamino(i-1,j);
print(”Borrar”);
return;
Para el ejemplo la repuesta que obtenemos del algoritmo 44 nos muestra los pasos que se realizaron para
obtenerlam´ınimadistanciadeedicio´n.Lasalidadelprogramasemuestraacontinuacio´n:
SinCambios
Insertar

350 Cap´ıtulo16 Programacio´nDina´mica
Insertar
SinCambios
Remplazo
Borrar
SinCambios
SinCambios
SinCambios

16.7 Distanciadeedicio´n 351
16.7.5.
Programasmencionadoseneltexto
16.7.6.
Solucio´nrecursivaalproblemadistanciadeedicio´n
import java . util .Scanner;
/
∗
Solucion recursiva al prob. de distancia de edicion
∗
Autor Jorge Teran
∗
/
∗
public class EditBrute
{
static String s = new String (” auspicio ”);
static String t = new String (”aprecio ”);
public static void main(String [] args)
{
System. out . printf (”Mejor Costo = %d n”,
\
Distancia Edicion( s. length () 1, t . length () 1));
− −
}
static int Distancia Edicion( int i , int j)
{
int empareja=0,insertar=0,borrar=0;
if (i == 0)
return j ;
if (j == 0)
return i ;
if (s.charAt(i) == t .charAt(j ))
empareja = Distancia Edicion(i 1, j 1) +0;
− −
else
empareja = Distancia Edicion(i 1, j 1) +1;
− −
insertar = Distancia Edicion(i , j 1) + 1;
−
borrar = Distancia Edicion(i 1, j) + 1;
−
return
Math.min(empareja , Math.min( insertar , borrar ));
}
}
16.7.6.1. Solucio´nnorecursivaalproblemadistanciadeedicio´n
import java . util .Arrays;
import java . util .Scanner;
/
∗
Solucion no recursiva al problema
∗

352 Cap´ıtulo16 Programacio´nDina´mica
Distancia de Edicion
∗
Autor Jorge Teran
∗
/
∗
public class DistanciaNoRecursivo
{
static int [][]m;
// static String s = new String (” gatos ”);
// static String t = new String (” pato ”);
static String t = new String (” auspicio ”);
static String s = new String (”aprecio ”);
public static void main(String [] args)
{
System. out . printf (”Mejor Costo = %d n”,
\
DistanciaEdicion(s , t ));
}
static int DistanciaEdicion(String s , String t)
{
int empareja=0,insertar=0,borrar=0;
int i = 0, j = 0, k = 0; / contadores /
∗ ∗
m = new int [t . length()+ 1][s. length () + 1];
// matriz de PD
for (i = 0; i <= s. length (); i++)
m[0][ i] = i ;
for (i = 0; i <= t . length (); i++)
m[i ][0] = i ;
for (i = 1; i < s. length (); i++)
for (j = 1; j < t . length (); j++)
{
if (s.charAt(i) == t .charAt(j ))
empareja =m[i 1][ j 1] +0;
− −
else
empareja = m[i 1][ j 1] +1;
− −
insertar = m[i ][ j 1] + 1;
−
borrar = m[i 1][ j] + 1;
−
m[i ][ j] = Math.min(empareja ,
Math.min( insertar , borrar ));
}
ImprimirMatriz(s , t );
return (m[s. length() 1][t . length () 1]);
− −
}
static void ImprimirMatriz(String t , String s)
{
char [] s1 = s. toCharArray ();
char [] t1 = t . toCharArray ();
System. out . print (” ”);
for ( int i = 0; i < s1. length ; i++)
{

16.7 Distanciadeedicio´n 353
System. out . print (” ”+s1[i ]);
}
System. out . println ();
for ( int i = 0; i < t . length (); i++)
{
System. out . print (t1[i]+” ”);
for ( int j = 0; j < s. length (); j++)
{
System. out . print (m[i ][ j] + ” ”);
}
System. out . println ();
}
}
}
16.7.6.2. Reconstruirlasolucio´ndelproblemadistanciadeedicio´n
import java . util .Arrays;
import java . util .Scanner;
/
∗
Solucion al problema Distancia de edicion
∗
Autor Jorge Teran
∗
Creamos una clase Par para guardar
∗
el predecesor , costo y metodo para
∗
imprimir la matriz de PD
∗
/
∗
public class EditDistanceBack1
{
static final int EMPAREJA = 0;
static final int INSERTAR = 1;
static final int BORRAR = 2;
static String t = new String (” auspicio ”);
static String s = new String (” aprecio ”);
// static String s = new String (” patos ”);
// static String t = new String (” gato ”);
static par [][] m = new
par[t . length()+ 1][s. length () + 1];
public static void main(String [] args)
{
System. out . printf (”Mejor costo = %d n”,
\
ProgramacionDinamica(s , t ));
reconstruirCamino(s. length() 1 , t . length () 1);
− −
}

354 Cap´ıtulo16 Programacio´nDina´mica
static int ProgramacionDinamica(String s , String t)
{
int i = 0, j = 0, k = 0; / contadores /
∗ ∗
int opt [] = new int [3]; / costo de las opciones /
∗ ∗
for ( int l = 0; l <= t . length (); l++)
for ( int l2 = 0; l2 <= s. length (); l2++)
m[l ][ l2] = new par ();
for (i = 0; i <= s. length (); i++)
{
m[0][ i ]. costo = i ;
if (i > 0)
m[0][ i ]. padre = INSERTAR;
else
m[0][ i ]. padre = 1;
−
}
for (i = 0; i <= t . length (); i++)
{
m[i ][0]. costo = i ;
if (i > 0)
m[i ][0]. padre = BORRAR;
else
m[i ][0]. padre = 1;
−
}
for (i = 1; i < s. length (); i++)
for (j = 1; j < t . length (); j++)
{
if (s.charAt(i) == t .charAt(j ))
opt[EMPAREJA] =m[i 1][j 1].costo +0;
− −
else
opt[EMPAREJA] = m[i 1][j 1].costo +1;
− −
opt[INSERTAR] = m[i ][j 1].costo + 1;
−
opt[BORRAR] = m[i 1][j ]. costo + 1;
−
m[i ][ j ]. costo = opt[EMPAREJA];
for (k = INSERTAR; k <= BORRAR; k++)
if (opt[k] <= m[i ][ j ]. costo)
{
m[i ][ j ]. costo = opt[k];
m[i ][ j ]. padre = k;
}
}
printMatrix (s , t );
return (m[s. length () 1][ t . length () 1]. costo );
− −
}
static int empareja(char c, char d)
{
if (c == d)

16.7 Distanciadeedicio´n 355
return 0;
return 1;
}
static void reconstruirCamino( int i , int j)
{
if (j== 1)
−
return ;
if (i== 1)
−
return ;
if (m[i ][ j ]. padre == 1) // fin cuando es m(0 ,0)
−
return ;
if (m[i ][ j ]. padre == EMPAREJA)
{
reconstruirCamino(i 1, j 1);
− −
if (s.charAt(i) == t .charAt(j ))
System. out . printf (”S”);
else
System. out . printf (”R”);
return ;
}
if (m[i ][ j ]. padre == INSERTAR)
{
reconstruirCamino(i , j 1);
−
System. out . printf (”I ”);
return ;
}
if (m[i ][ j ]. padre == BORRAR)
{
reconstruirCamino(i 1, j );
−
System. out . printf (”B”);
return ;
}
}
static void printMatrix (String t , String s)
{
char [] s1 = s. toCharArray ();
char [] t1 = t . toCharArray ();
System. out . print (” ”);
for ( int i = 0; i < s1. length ; i++)
{
System. out . print (s1[i]+” ”);
}
System. out . println ();
for ( int i = 0; i < t . length (); i++)
{
System. out . print (t1[i]+” ”);
for ( int j = 0; j < s. length (); j++)
{

356 Cap´ıtulo16 Programacio´nDina´mica
System. out . print (m[i ][ j ]. padre + ” ”);
}
System. out . println ();
}
}
static class par
{
int costo , padre;
}
}
16.8.
La subsecuencia comu´n m´as grande
16.8.1.
Enunciado
El problema de la subsecuencia comu´n mas grande (LCS por sus siglas en ingle´s: longest common subse-
quence)tratadehallarunasubsecuenciama´slargaqueescomu´naunconjuntodesecuencias.Esunamedida
desimilitudysurgenaturalmenteendistintasaplicacionespra´cticas,comobu´squedadepatronesenmole´cu-
las de ADN, comparacio´n de archivos, etc., [Wikipedia 2016b]. Este problema es un ejemplo t´ıpico en el
campo de la bio informa´tica donde generalmente hay que comparar cadenas de mole´culas para saber cuan
similaresson[ThomasH.CormenandRivest1990].
Elplanteamientodelproblemaescomosigue:
DadasdossecuenciasA[1...M]yB[1...N]diremosqueC[1...P]esunasubsecuenciadeB sila
primera puede obtenerse a partir de la segunda borrando 0 o ma´s letras conservando la posicio´n
relativadelasletrasrestantes.
Porejemplo:DadosA = ”abcde”B = ”bcdeadg”hallarlasubsecuenciama´slargaentreAyBseescribe
como LCS(A,B). Subsecuencias comunes de A y B tenemos de varias longitudes. De longitud 2 tenemos
ad,delongitudtressetienebcdybce.
Para resolver este problema una posible estrategia es partir del problema distancia de edicio´n, se cambian
loscostosasociados,solosecolocaunvalorma´ximoenelcostoderemplazo,dejandolosotroscostossin
cambios.
Enloquesiguedesarrollaremosunasolucio´nqueesigualdeeficienteparamostrarcomoseplantealamisma
desdeelpuntodelaprogramacio´ndina´mica.
Enesteproblemanodesarrollaremoselgrafodirigidoqueseformadadoqueesexactamenteigualalejercicio
deprogramacio´ndina´mica.
16.8.2.
Solucio´nporfuerzabruta
Supongamos que A = bcdeadg todas las posibles secuencias son: b,bc,c,bcd......bcdeadg Cua´ntas subse-
cuenciasexisten?Podemosverqueexisten2n subconjuntosquepodemosformar.Podemoshacerlomismo
conB =bcd,luegohallamoslassecuenciasigualesyescogemoslama´slarga.Cua´ntovalelacomplejidad?
Tenemos2nposiblesconjuntosquecompararestonosdicequelacomplejidadsera´delordendeO(n)=2n
Esunaalternativabuenaporqueproducelasolucio´n.¿Sera´ra´pido?obviamentenopensemosporejemploen

16.8 Lasubsecuenciacomu´nma´sgrande 357
una cadena de 30 de caracteres longitud, esto requerira´ comparar 1073741824 subconjuntos, que como se
dara´ cuentaesmuchotiempodeproceso.
16.8.3.
Solucio´nutilizandoprogramacio´ndina´mica
Lasolucio´ndeprogramacio´ndina´micaindicaque,sipodemosexpresarcomohallarelmejorS recursiva-
i
mentetendremosunasolucio´n
Como tenemos 2 secuencias requeriremos una tabla de dos dimensiones, Para almacenar los resultados
previos.Despue´sescribimosunprocedimientonorecursivoquellenelasentradas(i,j)delatablaasumiendo
queotrasentradasyasellenaron.Eltiempodeprocesosera´ igualaltaman˜odelatablamultiplicadoporel
tiempodellenarcadaentrada.
Elproblemainiciallopodemosdividirensubproblemasconlossiguientescriterios:
S =S S
1 2
∪
S sontodaslassecuenciasquecomienzanconA[1]
1
S elresto,comienzanconcualquierotraletra
2
¿ComosebuscaS ?
1
Reselelementoma´slargodeS yesR[1....p]
R[1]=A[1]
R[1]debeaparecerenB
B[k]=R[1]=A[1]
R[2..p]esunasubsecuenciadeR[2...m]yB[k+1...n]
Sea LCS(i,j) la subsecuencia comu´n ma´s larga de A[1...i] y B[1...j] Entonces los casos base son
LCS(0,j) = 0 y LCS(i,0) = 0. Luego, LCS(i,j) = 1 + LCS(i + 1,j + 1)siA[i] = B[j], y el
casogeneralLCS(i,j)=max(LCS(i+1,j),LCS(i,j+1))
Caracterizamoslaecuacio´nderecurrencia
0 sii=0
0 sij =0
LCS(i,j)=
 1+LCS(i+1,j+1) sii,j >0yA
i
=B
j
max(LCS(i+1,j),LCS(i,j+1)) si(i,j)>0yA =B
i j
6

Definimosnuestramatrizdeprogramacio´ndina´micaLCS(1...m,1...n)ycomencemosdeatra´sparaadelan-
te,yrecorremostodoslosvalorescomosemuestraenelalgoritmo45.
Elresultadoestara´ enlaprimeraposicio´ndelamatrizLCS[0][0].¿Cualeseltiempodeproceso?Comove
setienendosciclosanidadosquenosmuestranqueeltiempodeprocesoesproporcionalaO(n2).
16.8.3.1. Reconstruyendolasolucio´n
Nosolamenteesnecesariohallarelvaloro´ptimosinoqueesnecesarioreconstruirelcamino,estoesdecir
cualeslasubsecuenciaquetienelalongitudma´xima.

358 Cap´ıtulo16 Programacio´nDina´mica
Algoritmo45:Algoritmoparahallarlasimilituddedoscadenas
for([i=M 1,0])
−
for([j =N 1,0])
−
if(a(i)==b(j))
lcs[i][j]=lcs[i+1][j+1]+1;
else
lcs[i][j]=Math.max(lcs[i+1][j],lcs[i][j+1]);
Para reconstruir la solucio´n, una opcio´n es seguir las estrategias mostradas en el problema distancia de
edicio´n. Esto es crear una clase Par o definir un segundo arreglo donde se guarden los datos utilizados
parahallarlasolucio´n.
Enesteproblemaesposiblereconstruirlacadenama´slargasinutilizarespacioadicional.Paraestorecorre-
moslamatrizpartiendodelvaloro´ptimoydeacuerdoaladefinicio´ncuandoigualanlosvaloresdelasdos
cadenas imprimimos el valor. Para saber si debemos ir comparando los caracteres de la primera o segunda
cadenausamoslosresultadosenlamatrizqueindicacualeselpro´ximovaloraconsiderar.Elalgoritmo46
muestraestaimplementacio´n.
Algoritmo46:Algoritmoparahallarlasimilituddedoscadenas
i=0,j=0;
while(i<M andj <N)
if(a(i)==b(j))
print(a.charAt(i));
i++;
j++;
else
if(lcs[i+1][j]>=lcs[i][j+1])
i++;
else
j++;
PorejemplolascadenasA=abcdef yB =acfxproducenlasiguientetabla:
a c f x
a 3 2 1 0
b 2 2 1 0
c 2 2 1 0
d 1 1 1 0
e 1 1 1 0
f 1 1 1 0

16.8 Lasubsecuenciacomu´nma´sgrande 359
Elvalorbuscadoseencuentraenlaposicio´n(0,0)yes3.Partiendodelosvaloresdelascadenasbuscamos
la primera ocurrencia donde tienen un caracter en comu´n, es a y esta en la posicio´n cero. Se imprime.
Luego hay que comparar los valores lcs[i+1][j] >= lcs[i][j +1] y vemos que son iguales lo que hara´
queseincrementei,oj dandolapro´ximaposicio´ndelacadenaa.Esteprocesofinalmenteentiempolineal
imprimira´ lasecuenciabuscada.

360 Cap´ıtulo16 Programacio´nDina´mica
16.8.4.
Programasmencionadoseneltexto
16.8.4.1. Solucio´nalproblemadelasubsecuenciama´slarga
import java . util .Arrays;
/
∗
Solucion recursiva al prob.
∗
Subsecuencia Comun mas Larga
∗
Autor Jorge Teran
∗
/
∗
public class LCS
{
public static void main(String [] args)
{
String a = ”abcdef”;
String b = ”acfx”;
int M = a. length ();
int N = b. length ();
int [][] lcs = new int [M + 1][N + 1];
// Calcular todas las secuencias
// via programacion dinamica
for ( int i = M 1; i >= 0; i )
− −− {
for ( int j = N 1; j >= 0; j )
− −− {
if (a.charAt(i) == b.charAt(j ))
lcs [i ][ j] = lcs [i + 1][ j + 1] + 1;
else
lcs [i ][ j] = Math.max( lcs [i + 1][ j ] ,
lcs [i ][ j + 1]);
}
}
for ( int [] is : lcs )
{
System. out . println (Arrays . toString ( is ));
}
System. out . println (”LCS es: ” + lcs [0][0]);
// recuperar el LCS y imprimir
int i = 0, j = 0;
while (i < M && j < N)
{
if (a.charAt(i) == b.charAt(j ))
{
System. out . print (a.charAt(i ));
i++;
j++;
else if ( lcs [i + 1][ j] >= lcs [i ][ j + 1])
}
i++;
else
j++;
}

16.9 Problemadelasumadesubconjuntos 361
System. out . println ();
}
}
16.9.
Problema de la suma de subconjuntos
16.9.1.
Enunciado
Dadounconjuntodenu´merosenteros.¿Existealgu´nsubconjuntocuyasumaseaexactamenteS?
Paraentenderelproblemaconstruyamosunejemplo:
SeaX = 5,4,2,1 ylasumaquebuscamosS =10.
{ }
Unaprimeraideadesolucio´nesladehallartodoslossubconjuntosdeX yhallarlasumadeestosyverificar
quealgunosumeS.Ennuestroejemplolossubconjuntosson:
SubConjunto Suma
1 0
{}
2 5 5
{ }
3 4 4
{ }
4 1 1
{ }
5 2 2
{ }
6 5,4 9
{ }
7 5,1 6
{ }
8 5,2 7
{ }
9 4,1 5
{ }
10 4,2 6
{ }
11 1,2 3
{ }
12 5,4,1 10
{ }
13 5,4,2 11
{ }
14 5,1,2 8
{ }
15 4,1,2 7
{ }
16 1,2,4 7
{ }
Todoslossubconjuntosdeunconjuntodenelementoses2n,enelejemplo24 = 16.Eltiempodeproceso
(complejidad) sera´ proporcional a 2n que claramente es un problema exponencial. Con una cantidad de
elementosgrandeeltiempodeprocesoesinaceptable.
16.9.2.
Grafoquerepresentalasolucio´n
Para entender este problema vamos a construir un grafo en base de los elementos del conjunto X =
7,4,6,3 ylasumaquebuscamosS =10.Comoseveexistendossoluciones 4,6 y 3,7 .
{ } { } { }
PrimeroordenamosloselementosdeX = 3,4,6,7 ysepartedesde0hastallegarlasumaquebuscamos.
{ }
Colocamosenlara´ızdelgrafoelcero,yluegoiremoscolocandoalaizquierdaloselementosqueseincluyen
enlasolucio´nyenladerechalosquenoseincluyen.Enlosarcosanotamosloselementosincluidosyenlos
nodoslassumas.Despue´sdeconsiderarelprimerelemento,el3,obtenemoselgrafosiguiente:

362 Cap´ıtulo16 Programacio´nDina´mica
0
considera el 3 no considera 3
3 0
Continuandoconelsiguienteelementoel4:siseincluyeloregistramosalaizquierda,entoncesenelnodo
3registremoslosefectosdeincluironoelelemento,obteniendo:
0
considera el 3 no considera 3
3 0
considera 4 no considera 4
7 3
Ahoracuandotratamosdeincluirelelemento6,sevequeseexcedelasumabuscadaquees10,motivopor
elcualpusimosunaxenestenodo.Sinoseincluyesemantieneelvalordelnodopadre,elresultadoesel
siguiente:
0
3 3
3 0
4 4
7 3
6 6
X 7
Alnoconsiderarel4,esposibletomarencuentael6yel7.Sevequealescogerel6llegamosasumar9y
conel7sesuma10obteniendounresultado,elgrafoes:

16.9 Problemadelasumadesubconjuntos 363
0
3 3
3 0
4 4
7 3
6 6 6 6
X 7 9 3
7 7
X 10
Finalmentecontinuamoselprocesoyhallatodoslossubconjuntosquesuman10.ELgrafofinales:
0
3 3
3 0
4 4 4 4
7 3 4 0
6 6 6 6 6 6 6 6
X 7 9 3 10 4 6 0
7 7 7 7 7 7
X X 10 X X 7
Unasegundaalternativadeconstruirelgrafoescomenzardelvalorbuscado,enelejemploesel10,yluego
irrestandolosvaloresqueformanpartedelsubconjuntoescogido.Enestecasolosnodoscuyovalorsonlos
quesumanelvalorbuscado.Elgrafosiguientemuestraestecaso.

364 Cap´ıtulo16 Programacio´nDina´mica
10
3 3
7 10
4 4 4 4
3 7 6 10
6 6 6 6 6 6 6 6
X 3 1 7 0 6 4 10
7 7 7 7 7 7
X X 0 X X 3
16.9.3.
Ecuacio´nderecurrencia
Del desarrollo visto cuando se incluye un elemento en el subconjunto hay que restar este valor de la suma
buscada,subSetsum(n 1,suma set[n 1].Encasodenoincluirelelementonoserestadelasuma
− − −
buscada,subsetSum(n 1,suma),comosevio´ enenelgrafosoloocurreunouotro.
−
Ninguna recursio´n esta´ completa sin los casos base, que quedan especificados de las condiciones iniciales,
silasumaes0esposibleconstruirestasumaalnoescogerningu´nelementoysilasumaesmayora0yno
quedanelementosparaprocesarnoexisteunasolucio´n.
false sisuma>0
&&n==0

subsuma(n,suma)= t sr uu be
suma(n 1,suma)
sisuma==0 (16.9.1)
− k
subsuma(n 1,suma set[n 1]) otroscasos
Paramejorareltiempodeprocesocuandoseen− cuentraun− elemento−
cuyovaloresmayoralasumaquese
busca,nohayqueincluiresteelementoysemantienelasuma.
Elalgoritmo47implementalaecuacio´nderecurrencia:
16.9.4.
Solucio´niterativautilizandoProgramacio´nDina´mica
Para desarrollar la solucio´n iterativa seguiremos la estrategia comu´n que es la de construir una matriz e
inicializarconlosvaloresquerepresentanelcasobase,quesonloqueterminanlarecursio´n.Enelproblema
que estamos resolviendo tenemos los elementos de un conjunto que colocaremos en las filas.Para la suma
quesequierehallarutilizaremoslascolumnas.ElejemploX = 7,4,6,3 ylasumaquebuscamosS =10,
{ }
produceelcuadro16.1.
Sumaceroesposiblehallaralnoescogerelementosporestolaprimeracolumnasehainicializadoen0.

16.9 Problemadelasumadesubconjuntos 365
Algoritmo47:Implementacio´ndelalgoritmosubsetSum
boolean subsetSum(n,suma)
if(suma=0)
returntrue;
if(n=0&&suma!=0)
returnfalse;
if(set[n 1]>suma)
−
returnsubsetSum(n-1,suma);
returnsubsetSum(n-1,suma) subsetSum(n-1,suma-set[n-1]);
k
0 1 2 3 4 5 6 7 8 9 10
3 T F F T F T T T T T T
4 T
6 T
7 T
Cuadro 16.1 SubsetSumvaloresinicialesdelasolucio´niterativa
Conrelacio´nalaprimerafilapodemos verqueunasumaconvalor 3puede hallarseescogiendo el3.Esto
hacequeestevalorseaverdaderoyporelmismomotivoenelrestodelascolumnaselvalorinicialenfalso.
Para llenar el resto de la tabla es necesario tomar en consideracio´n la ecuacio´n recursiva que indica
subsuma(n 1,suma)
− k
subsuma(n 1,suma set[n]) que significa que si el valor de la fila anterior y la misma columna es
− −
verdaderosedebetomarestevaloryenotrocasoverificarsilacolumnadespue´sderetrocederlacantidad
decolumnasqueindicaelvalordelsubconjuntoesverdadero,querepresentaqueestevalorsepuedeformar
conestevalor.Elcuadro16.1resultantees:
0 1 2 3 4 5 6 7 8 9 10
3 T F F T F F F F F F F
4 T F F T T F F T F F F
6 T F F T T F T T F T T
7 T F F T T F T T F T T
Cuadro 16.2 SubsetSumvaloresfinalesdelasolucio´niterativa
Elalgoritmo48muestraestasolucio´n:

366 Cap´ıtulo16 Programacio´nDina´mica
Algoritmo48:Implementacio´ndelalgoritmoiterativodesubsetSum
for(i=[1,n))
for(j=[1,suma])
matPd[i][j]=matPd[i-1][j];
if(matPd[i][j]=false&&j >=set[i])
matPd[i][j]=matPd[i][j]——matPd[i-1][j-set[i]];
16.10.
Reconstruyendo la Soluci´on
Comenzando de la u´ltima posicio´n de la tabla 16.3 vemos que el valor verdadero viene de la fila anterior,
estoindicaqueunelementodelasolucio´nes6.Enlafilaanteriorretrocedemos7columnas.Estonoshace
llegar alacolumna devalor 4,yseve que viene delacolumna anterior,por loque estaen lasolucio´n. Se
subeunacolumnayrecorremos4columnasalaizquierdaparaobtenercero.Unasolucio´nes6,4.
Elcuadro16.3muestraelestadofinalyelprocesodereconstruccio´ndeunasolucio´n.
0 1 2 3 4 5 6 7 8 9 10
3 T F F T F F F F F F F
4 T F F T T F F T F F F
←
6 T F F T T F T T F T T
↑ ←
7 T F F T T F T T F T T
↑
Cuadro 16.3 Reconstruyendolasolucio´n

16.10 ReconstruyendolaSolucio´n 367
16.10.1.
Programasmencionadoseneltexto
16.10.1.1. Solucio´nrecursivaalproblemasubsetsum
public class PruebaSubSet
{
// Solucion recursiva al problema subsetsum
static int set [] = 0,3, 4, 6, 7 ;
{ }
public static void main(String args [])
{
int suma = 5;
int n = set . length ;
if (subsetSum(n, suma) == true )
System. out . println (”Existe un ”+
”subconjunto con suma ” + suma);
else
System. out . println (”No Existe un ”+
”subconjunto con suma ” + suma);
subIterativo (n, suma);
}
static boolean subsetSum( int n, int suma)
{
// casos base
if (suma == 0)
return true ;
if (n == 0 && suma != 0)
return false ;
// cuando se excede la suma buscada
// se deja de buscar
if ( set [n 1] > suma)
−
return subsetSum(n 1, suma);
−
// Decidir si incluir o no el elemento
return subsetSum(n 1, suma)
− ||
subsetSum(n 1, suma set [n 1]);
− − −
}
}
16.10.1.2. Solucio´niterativaalproblemasubsetsum
public class PruebaSubSet
{
// Solucion iterativa al problema subsetsum

368 Cap´ıtulo16 Programacio´nDina´mica
static int set [] = 3, 4, 6, 7 ;
{ }
public static void main(String args [])
{
int suma = 5;
int n = set . length ;
if ( subIterativo (n, suma) == true )
System. out . println (”Existe un ” +
”subconjunto con suma ” + suma);
else
System. out . println (”No Existe un ” +
”subconjunto con suma ” + suma);
}
static boolean subIterativo ( int n, int suma)
{
boolean matPd[][] = new boolean[n+1][suma + 1];
for ( int i = 0; i < n; i++)
matPd[i ][0] = true ;
for ( int i = 1; i <= suma; i++)
if (i==set [0])
matPd[0][ i] = true ;
else
matPd[0][ i] = false ;
for ( int i = 1; i < n; i++)
{
for ( int j = 1; j <= suma; j++)
{
matPd[i ][ j]=matPd[i 1][j ];
−
if (matPd[i ][ j]==false && j>=set [i ])
matPd[i ][ j]= matPd[i ][ j ]
||
matPd[i 1][j set [i ]];
− −
}
}
return matPd[n 1][suma];
−
}
}

16.11 EjerciciosPropuestos 369
16.11.
Ejercicios Propuestos
16.11.1.
SuperSuma
Problema1308,disponibleenhttps://jv.umsa.bo/
Lafuncio´nSuperSumasedefinecomo:
SuperSuma(0,n)=n,paratodonpositivo
SuperSuma(k,n)=SuperSuma(k 1,1)+SuperSuma(k 1,2)+...+SuperSuma(k 1,n),para
− − −
todoenteropositivok,n.
Dadosk,n,devuelvaelvalorparaSuperSuma(k,n).
Entrada
Laentradaconsistedemu´ltiplescasosdeprueba.Cadacasodepruebaestaenunalo´neaquetienelosnu´mero
(1 k,n 20),separadosporunespacio.
≤ ≤
Salida
Escribaenunal´ıneaelresultadodeSuperSuma(k,n).
Ejemplos
1 3
Respuesta:6
Cuandok =1,SuperSumaesigualalasumadelosn=3nu´meros:1+2+3=6.
2 3
Respuesta:10
SuperSuma(2,3)=SuperSuma(1,1)+SuperSuma(1,2)+SuperSuma(1,3)=1+3+6=10.
Ejemplosdeentrada Ejemplosdesalida
1 3 6
2 3 10
4 10 2002
10 10 167960

370 Cap´ıtulo16 Programacio´nDina´mica
16.11.2.
RecaudandoFondos
Problema1556,disponibleenhttps://jv.umsa.bo/.
Enunpequen˜opueblotodaslascasassehanconstruidoenc´ırculoalrededordeunaplaza.Lehanasignado
latareaderecaudardonativosparalarestauracio´n.
Cada residente del pueblo, ubicado al contorno de la plaza, esta´ deseoso de donar una cierta cantidad de
dinero.Sinembargonadieesta´ deacuerdoencontribuiraunfondoenelcualsusvecinosqueseencuentra
en la puerta contigua, hayan contribuido. Los vecinos que viven en la puerta contigua siempre se listan
consecutivamente.Lau´ltimacasatambie´nesvecinadelaprimera.
Halleelma´ximodineroquepuedeserrecaudado.
Porejemplo,dadalasecuenciadedonativos10,3,2,5,7,8,elvalorma´ximoseobtienecon10+2+7.Es
mejor10+5+8,sinembargoel8y10correspondenavecinos.Elvalorma´ximoquesepuederecaudares
19.
Entrada
La entrada consiste de varios casos de prueba. La primera l´ınea contiene un nu´mero (2 N 40)
≤ ≤
que representa el nu´mero de personas. Luego siguen (0 d 1000) valores separados por espacio
i
≤ ≤
representando el valor que cada vecino puede donar. Los casos de prueba terminan cuando no hay ma´s
datos.
Salida
Porcadacasodepruebaescribaenunal´ınealama´ximadonacio´nquepuedeobtener.
Ejemplos de entrada
6
10 3 2 5 7 8
2
11 15
7
7 7 7 7 7 7 7
10
1 2 3 4 5 1 2 3 4 5
40
94 40 49 65 21 21 106 80 92 81 679
4 61 6 237 12 72 74 29 95 265 35
47 1 61 397 52 72 37 51 1 81 45
435 7 36 57 86 81 72
Ejemplos de salida
19
15

16.11 EjerciciosPropuestos 371
21
16
2926

372 Cap´ıtulo16 Programacio´nDina´mica
16.11.3.
LaSubsecuenciaascendentema´slarga
Problemanu´mero1554,disponibleenhttps://jv.umsa.bo//
La secuencia ascendente ma´s larga se define como la secuencia ma´s larga que podemos hallar quitando
algunoselementos.Parasolucionaresteproblematambie´nutilizaremosprogramacio´ndina´mica.Porejemplo
sealasecuencia:(10,22,9,33,21,50,41,60,80).Lasecuenciaascendentema´slargaquepodemosencontrar
esdelongitud6yes(10,22,33,50,60,80).Sivemoslasecuencia(6,3,5,2,7,8,1)tenemoslassiguientes
secuencias:
Subsecuencianoacendente:(5,2,1)
Subsecuenciaascendente:(3,5,9)
Subsecuenciaascendente:(2,7,8)
Lasubsecuenciaascendentema´slarga:(3,5,7,8)
Entrada
Laentradaconsistedemu´ltiplescasosdeprueba.Cadacasodepruebavieneendosl´ıneas.Laprimeral´ınea
contiene elnu´mero N 10000 de elementos de lasecuencia. La siguiente l´ınea tiene N nu´meros enteros
≤
quesonloselementosdelasecuencia.Laentradaterminacuandonohayma´sdatos.
salida
Porcadacasodeentradaescribaeltaman˜odelasubsecuenciaascendentema´slargaquesepuedeformar.
Ejemplosdeentrada Ejemplosdesalida
9 6
10 22 9 33 21 50 41 60 80 4
7
6 3 5 2 7 8 1

16.11 EjerciciosPropuestos 373
16.11.4.
Secuenciasquesubenybajan
Problemanu´mero1555,disponibleen:https://jv.umsa.bo/
Unasecuenciadenu´merossedenominaquesubeybajasiladiferenciadenu´merossucesivosalternaentre
nu´merosnegativosypositivos.Laprimeradiferenciasiexistepuedeserpositivaonegativa.
Unasecuenciacondosomenosnu´meroseslasecuenciatrivial.
Porejemplolasecuencia(1,7,4,9,2,5)tienelapropiedadsubeybajaporquelasdiferencias(6, 3,5, 7,3)
− −
son alternadamente positivas y negativas. En contraste la secuencia (1,4,7,2,5) no es una secuencia sube
ybajaporquelaprimeradiferenciaespositiva,Lasecuencia(1,7,4,5,5)tampocoesunasecuenciasubey
bajaporquelau´ltimadiferenciaescero.
Dada una secuencia de enteros, devuelva la longitud ma´xima de la subsecuencia sube y baja que se puede
formar. Una subsecuencia se obtiene borrando algunos elementos (tal vez cero) de la secuencia original,
dejandoloselementosrestantesensuordenoriginal.
Entrada
La entrada consiste de varios casos de prueba. La primera l´ınea de cada caso de prueba tiene el nu´mero
(0 N 50 de elementos de la secuencia. La segunda l´ınea de cada caso de prueba contiene los
≤ ≤
(0 N 1000) nu´meros de la secuencia separados por un espacio. La entrada termina cuando no hay
i
≤ ≤
ma´sdatos.
Salida
Paracadacasodepruebaimprimaenunal´ınealama´ximasubsecuenciaquesubeybajaquesepuedaformar.
Ejemplos de entrada
6
1 7 4 9 2 5
10
1 17 5 10 13 15 10 5 16 8
1
44
9
1 2 3 4 5 6 7 8 9
19
70 55 13 2 99 2 80 80 80 80 100
19 7 5 5 5 1000 32 32
50
374 40 854 203 203 156 362 279 812
955 600 947 978 46 100 953 670 862
568 188 67 669 810 704 52 861 49 640
370 908 477 245 413 109 659 401 483
308 609 120 249 22 176 279 23 22 617
462 459 244

374 Cap´ıtulo16 Programacio´nDina´mica
Ejemplos de salida
6
7
1
2
8
36

16.11 EjerciciosPropuestos 375
16.11.5.
Dulces
Problemanu´mero1552,disponibleenhttps://jv.umsa.bo/
Carlitosesunnin˜oadictoalosdulces.Hastasesubscribio´ alarevistaespecializadaendulcesqueloescogio´
paraparticiparenelconcursointernacionaldeescogerdulces.
Enesteconcursoexisteunnu´meroaleatoriodecajasquecontienendulcesyestadispuestasenM filascon
N columnas,as´ıquesetienenuntotaldeM N cajas.Cadacajatieneunnu´meroindicandocuantosdulces
×
contiene.
Elconcursantepuedeelegirunacajacualquierayobtenertodoslosdulcesquecontiene.Perosiemprehay
unatrampa,cuandoescogeunacajatodaslascajasdelafilasinmediatamenteencimaeinmediatamenteabajo
delacajaescogida,sevac´ıan,as´ıcomolacajadelaizquierdaylacajadeladerechadelacajaescogida.
Elconcursantecontinu´ahastaquenohayma´sdulcesdisponibles.
La figura siguiente ilustra esto, paso a paso. Cada celda representa una caja y el nu´mero de dulces que
contiene. En cada paso la caja escogida esta´ en un c´ırculo y las cajas sombreadas son la que se se vac´ıan.
Despue´sdeochopasoseljuegoseterminayCarlitosescogio´ 10+9+8+3+7+6+10+1=54dulces.
Paranu´merospequen˜osdeM yN,Carlitospuedemuyfa´cilmentehallarelma´ximonu´merodedulcesque
puede escoger, sin embargo cuando los nu´meros son altos esta completamente perdido. ¿Puede ayudar a
Carlitosamaximizarelnu´merodedulucesquepuedealzar?
Entrada
Laentradaconsistedevarioscasosdeprueba.Laprimeral´ıneadecadacasodepruebacontienelosenteros
positivosM yN (1 M N 105)separadosporunespacio,indicandoelnu´merodefilasycolumnas
≤ × ≤
respectivamente. Las siguientes M l´ıneas contienen N enteros separados por un espacio, representando el
nu´meroinicialdedulcesenlacajacorrespondiente.Inicialmentecadacajatendra´almenos1ycomoma´ximo
103dulces.
Elfinaldelaentradaserepresentaporunal´ıneaquecontienedoscerosseparadosporunespacio.

376 Cap´ıtulo16 Programacio´nDina´mica
Salida
Paracadacasodepruebaenlaentrada,suprogramadebeimprimirenunasolal´ınealacantidadma´ximade
dulcesqueCarlitospuedealzar.
Ejemplosdeentrada Ejemplosdesalida
5 5 54
1 8 2 1 9 40
1 7 3 5 2 17
1 2 10 3 10
8 4 7 9 1
7 1 3 1 6
4 4
10 1 1 10
1 1 1 1
1 1 1 1
10 1 1 10
2 4
9 10 2 7
5 1 1 5
0 0

16.11 EjerciciosPropuestos 377
16.11.6.
Pal´ındrome
Problemanu´mero1553disponibleenhttps://jv.umsa.bo
Un pal´ındrome es una cadena que se lee igual de izquierda a derecha como lo hace desde la derecha. Por
ejemplo,I,GAGyMADAMsonpal´ındromes,peroADAMnoloes.Enestesentido,consideramostambie´n
lacadenavac´ıacomounpal´ındrome.
De cualquier cadena no palindro´mica, siempre se puede quitar algunas letras, y obtener una subsecuencia
palindro´mica.Porejemplo,dadalacadenadeADAM,seeliminalaletraMyobtenerunpal´ındromeADA.
Escribaunprogramaparadeterminarelpal´ındromedemayorlongitudquesepuedeobtenerapartirdeuna
cadena.
Entrada
Laprimeral´ıneadeentradacontieneunnu´meroentero(T 60).CadaunadelassiguientesT l´ıneasesuna
≤
cadena,cuyalongitudessiempremenorque1000.
Parael90%deloscasosdeprueba,cadenadelongitudmenoroigualque255.
Salida
Paracadacadenadeentrada,elprogramadebeimprimirlalongituddelmayorpal´ındromesepuedeobtener
mediantelaeliminacio´ndecerooma´scaracteresdelamisma.
Ejemplosdeentrada Ejemplosdesalida
3 3
ADAM 5
MADAM 13
supercalifragilisticespialidoso

378 Cap´ıtulo16 Programacio´nDina´mica
16.11.7.
Computadoradecadenas
Problemanu´mero164disponibleenhttps://uva.onlinejudge.org
Extelacabadesacarsunuevacomputadora,unacomputadoradeprocesamientodecadenasllamadaX9091.
Seesperaquetengaalgu´nvalorencriptograf´ıaycamposrelacionados.(Serumoreaquelostaiwanesesesta´n
trabajandoenunclonquecorregira´ ensayosdelaetapa1,peroignoraremostaleserrores).
Esteequipoaceptara´ cadenasdeentradayproducira´ cadenasdesalidadeellas,dependiendodelprograma
cargadoenesemomento.Elchipeslou´ltimoentecnolog´ıaRISCporlosque,so´lotienetresinstrucciones
detransformacio´n
borraruncaracterenunaposicio´nparticular
insertaruncaracterenunaposicio´nparticular
cambiaruncaracterenunaposicio´nparticularporuncaracterdiferente.
Los programas para esta ma´quina esta´n escritos en una forma de co´digo ma´quina donde el co´digo para la
instruccio´n(D,IoC)esta´ enelformatoZXdd,Xesuncaracteryddrepresentaunnu´merodedosd´ıgitos.
Unprogramaseterminaconunainstruccio´ndeparadaespecialqueconsisteenlaletraE.
Tenga en cuenta que cada instruccio´n funciona en la cadena en memoria en el momento en que se ejecuta
la instruccio´n. Para ver co´mo funciona todo esto, considere el siguiente ejemplo. Se desea transformar la
cadenaabcdealacadenabcgfe.Estopuedelograrsemedianteunaseriedecomandosdecambio,peronoes
m´ınimo.Elsiguienteprogramaesmejor:
abcde
Da01 bcde %vea que la letra $a$ es necesaria porque es verificado por el hardware
Cg03 bcge
If04 bcgfe
E bcgfe %termina el programa
Escribaunprogramaqueleadoscadenas,(lacadenainicialylacadenadedestino)yproduzcaelprograma
X9091minimonecesarioparatransformarlacadenadeentradaalacadenadesalida.Cualquiersolucio´nque
cumplaestecriteriosera´ aceptada.
Entrada
Laentradaconsistedemu´ltiplesl´ıneascadaunacondoscadenasseparadasexactamenteporunespacio.La
entradaterminaenunal´ıneaquecontieneunsolocaracterel#.
Salida
Lasalidaconsisteenunaseriedel´ıneas,unaporcadal´ıneadeentrada.Cadal´ıneaconsistedeunprograma
enellenguajeX9091.

16.11 EjerciciosPropuestos 379
Ejemplosdeentrada Ejemplosdesalida
abcde bcgfe Da01Cg03If04E
#

380 Cap´ıtulo16 Programacio´nDina´mica
16.11.8.
DistanciadeEdicio´nyProcesodeTransformacio´n
Problemanu´mero526disponibleenhttps://uva.onlinejudge.org
Ladistanciadeedicio´nesunenterononegativoquemideladistanciaentredoscadenas.Ladefinicio´nes:
unalistadetransformacio´ndeunalistadecadenas,dondecadacadena,exceptolau´ltima,puedecambiarsea
lacadenadespue´sdeagregaruncara´cter,borraruncara´cteroreemplazaruncara´cter.Lalongituddeunalista
de transformacio´n es el recuento de cadenas menos 1 (que es el recuento de operaciones para transformar
estasdoscadenas).Ladistanciaentredoscadenaseslalongituddeunalistadetransformacio´ndeunacadena
alaotraconlalongitudm´ınima.Usteddebeescribirunprogramaparacalcularladistanciaentredoscadenas
ydarlacorrespondientelistadetransformacio´n.
Entrada
Laentradaconsistededoscadenas,cadaunaocupaunal´ınea,lalongituddeunacadenanoesmayora80
caracteres.Laentradaterminacuandonohayma´sdatos.
Salida
Paracadapardecadenas,debedarunnu´meroenteroparaindicarlalongitudentreellasenlaprimeral´ınea,
y en las siguientes l´ıneas de la secuencia de comandos para transformar la cadena 1 a la cadena 2. Cada
comandoseimprimeenunal´ınea,conelsiguienteformato:
Insert pos , valor
Delete pos
Replace pos , valor
donde pos es la posicio´n en la cadena y debe estar entre 1 y la longitud de la cadena. Valor, es el caracter.
Existenmuchassoluciones,sinembargoserequiereunasoladeellas.
Ejemplosdeentrada Ejemplosdesalida
abcac 3
bcd 1 Delete 1
aaa 2 Replace 3,d
aabaaaa 3 Delete 4
4
1 Insert 1,a
2 Insert 2,a
3 Insert 3,b
4 Insert 7,a

16.11 EjerciciosPropuestos 381
16.11.9.
SecuenciadeBu´squedaenunaBasedeDatosdebiolog´ıa molecular
Problemanu´mero1192disponibleenhttps://uva.onlinejudge.org
Los bio´logos moleculares frecuentemente comparan las bio-secuencias para ver si existen similitudes con
la esperanza de que Lo que es cierto de una secuencia es tambie´n cierto en su ana´logo. En este problema,
nos centramos en las secuencias de a´cido nucleico Que se componen de cuatro s´ımbolos ✭✭A✮✮, ✭✭C✮✮, ✭✭G✮✮ o
✭✭T✮✮. Generalmente, tales comparaciones implican alinear secciones De las dos secuencias de una manera
queexponelassimilitudesentreellas.Dadaunasecuenciadeconsultayunconjuntodealmacenadasenuna
basededatos,selepedira´ queescribaunprogramaquebuscaenlabasededatosyhallelasecuencia que
tienelapuntuacio´ndesimilitudma´sgrandeconlasecuenciadeconsulta.
La puntuacio´n de similitud entre la secuencia de consulta y una secuencia de base de datos es la suma de
laspuntuacionesdealineacio´nDelosparesalineadosdes´ımbolosdeunaalineacio´ndelasdossecuencias.
Dos s´ımbolos ide´nticos que son alineados reciben una puntuacio´n de +5 mientras que un par de s´ımbolos
no coincidentes tiene una puntuacio´n de -4. Una brecha es introducida en una alineacio´n si un s´ımbolo en
unasecuencia noesta´ alineado cons´ımbolosenelotro.Lapenalizacio´n porunabrechaesunapuntuacio´n
de -7. Por ejemplo, dada una secuencia de consulta m = GAAGGCAy una base de datos Secuencia n =
GCAGAGCA,lasiguienteeslaalineacio´nentreellas(losparesalineadosdes´ımbolosseescribenunopor
encimadelotro)tieneunapuntuacio´ndesimilitudde5+(-4)+5+5+(-7)+5+5+5=21.
Sequence m: G A A G - G C A
Sequence n: G C A G A G C A
Veaquelabrechaenlaalineacio´npresentada,lahemosrepresentadapor .Elalgoritmodeprogramacio´n
−
dina´micaproveeunaestrategiamatema´ticamenterigurosa,pararesolveresteproblema.
Entrada
Laentradaconsistedeunasecuenciadebu´squedaenlasprimerasdosl´ıneasyunalistadesecuencia,cada
una en dos l´ıneas, la primera es el nombre de la secuencia y la segunda la secuencia. Existe una l´ınea en
blancoentredossecuenciasadyacentes.
Salida
La salida indica la secuencia que tiene el mayor puntaje de similitud con la secuencia de bu´squeda. El
resultadodebeimprimirseenelsiguienteformato:
The query sequence is:
(la secuencia de busqueda)
The most similar sequences are:
(dtos de la secuencia 1)
The similarity score is: (grado de similitud)
(datos de la secuencia 2)
The similarity score is: (grado de similitud)

382 Cap´ıtulo16 Programacio´nDina´mica
Ejemplosdeentrada Ejemplosdesalida
>query The query sequence is:
ACGGG ACGGG
>seq1 The most similar sequences are:
ACGGT ACGGGG
>seq2 The similarity score is: 18
ACGGGG AACGGG
>seq3 The similarity score is: 18
TCCGGTT
>seq4
TCGGG
>seq5
AACGGG

A
Juez Virtual de la Carrera de Inform´ati-
ca
A.1.
Introduccio´n
El juez virtual de la carrera de informa´tica es un programa cuya finalidad es la de verificar programas
desarrolladosenJavayC,C++,queseancorrectos.Estaverificacio´nserealizaenbasededatosdeprueba.
El documento esta´ destinado a la presonas que quieren aprender a programar, para que puedan hacer uso
efectivodeljuez.
A.2.
Comenzar
Paraempezardebedirigirsealap[aginadeljuezcuyadireccio´n(figura:A.1)es:www.jv.umsa.bo.
En la pa´gina se visualizan pestan˜as: Principal, problemas, estado, ranklist, concursos, FAQs y en una
posicio´nizquierdasuperiorderechaEntrarRegistro.
A.3.
Registrarse
Enlapartesuperiorderechasecuentaconunenlacepararealizarelregistro(figura:A.1):
Enlapa´ginaderegistro(figura:A.2debellenartodoslosdatosrequeridos.Debetenercuidadodeproporcio-
nardatosquerecuerde,elnombredeusuariosera´conelquesera´identificadoylacontrasen˜alaclaveparasu
ingreso.Esimportantequeproporcioneuncorreoactivoynoolvidarelcaptcha,parafinalizaroprimacrear
ylistopuedeingresaraljuezyresolverproblemas.
A.4.
Ingresar con mi cuenta de usuario
Dirigirselapa´ginaprincipalyoprimirelenlacedeentrar(figura:A.4)
Ingresesuusuarioconelqueseregistroeneljuez.
Ingresarsucontrasen˜a.
PresionarSubmitparaingresar.
Unavezquehayaingresadoaljueznotaraquesuusuarioaparecera´ enlaesquinasuperiorderecha
A.5.
Env´ıo de problemas
Muyindependientedelosconcursossetienenlaopcio´nderesolvertodoelconjuntodeproblemasdisponibles
eneljuez.Paralocualsedebedirigiralapartedeproblemas:
Para poder enviar un problema (figura A.3) se debe ingresar al enunciado del problema por ejemplo
resolvamoselproblema1000A+B.
Cadaproblematienevariosconceptosquedescribimos
383

384 Ape´ndiceA JuezVirtualdelaCarreradeInforma´tica
Figura A.1 JuezVirtual
Descripcio´n.-Describeelenunciadodelproblema.
Entrada.-Describelaformaenlaqueesta´nlosdatosdeentrada.
Salida.-Describecomoseesperaquepresentelasolucio´ndelproblema.
Ejemplodeentrada.-Esteesunejemplodecomosonsusdatosdeentrada.
Ejemplodesalida.-Estaeslasolucio´nenelformatoesperadoparalosdatosdeentrada.
Enelproblema1000queresolveremosnosmuestralainformacio´ndelaimagenA.4
Si leemos el enunciado nos indica que debemos leer dos nu´meros A,B y luego imprimir el resultado. El
programadebeleerlosdatosdeltecladoymostrarelresultadoenlapantalla.Nosedebenincluirmensajes
tales como ingrese A, la respuesta es, etc. La respuesta debe tener un formato ide´ntico al presentado en el
ejemplo.
Paraenviarunasolucio´n(figura:A.5)primerosedebeescogerellenguajedeprogramacio´n,queseencuentra
alcentrodelapantalla.EnelcasodeJavalaclasedebetenerelnombredeMainyelme´todoprincipaldebe
llamarsemain.Hayquerecalcarqueelprogramadebeescribirseenunsoloarchivo.
EnsegundolugarcopiamoselprogramaenrecuadroysedebeoprimirelenlacedeENVIAR.
Elprogramaqueresuelveelproblema1000eselsiguiente:
1 import java . util . ;
∗
2
3 public class Main
{
4 public static void main(String args [])
{
5 Scanner cin = new Scanner(System. in);
6 int a, b;
7 while (cin .hasNext() )
{
8 a = cin . nextInt () ; b = cin . nextInt () ;
9 System. out . println (a + b);

A.5 Env´ıodeproblemas 385
Figura A.2 Registrodeusuarionuevo
10
}
11
}
12
}
LaclaseScannereslaquenospermiteleerlosdatosdelteclado.Elme´todohasNext()permitesabersiexisten
ma´sdatosenelarchivodeentrada.Estoasociadoalainstruccio´nwhilenospermiteprocesartodoslosdatos
delaentrada.
Unavezcopiadoelco´digoypresionadalateclaENVIAR,seevaluara´lasolucio´n,lasposiblesrespuestasque
nospuededareljuezson:
Pending.-Indicaqueau´nesta´ pendientederevisio´n.Puedeserqueeljueztengamuchosenvios.

386 Ape´ndiceA JuezVirtualdelaCarreradeInforma´tica
Figura A.3 Env´ıodeproblemas
Pending Rejudge.- Rejudge, significa que se ha decidio´ volver a evaluar los env´ıos de un problema
especifico.Estoocurrecuandolosautoresdelosproblemasdescubrenerroresenlosdatosdepruebay
porlotantoesnecesario,volverarevisartodoslosenv´ıos.Estopuedehacerqueprogramasaceptados,
luegoseconsiderenfallidosytambie´nproblemasnoaceptadosahoraseconsiderencorrectos.
Compiling.-Indicaqueelprogramaesta´ siendocompilado.
Running & Rejudging. Running indica que el programa esta´ siendo procesado y rejudging que esta´
volviendoajuzgar.
Accepted.-Estoesloqueesperamos.Lasolucio´nqueenviamosescorrectayhasidoaceptada.
PresentationError.-Esteerrorsepresentacuandohayespaciosadicionalesenlarespuesta.Estopuede
serunooma´sespaciosalfinaldelal´ınea.Unal´ıneaenblancoquefaltaosobraenunarespuesta,etc.
Significaqueeliminandolosespaciosprobablementeseobtengaelresultadoesperado.

A.5 Env´ıodeproblemas 387
Figura A.4 Enunciadodelejerciciodeprueba
Figura A.5 Envio´ deunprograma
WrongAnswer.Indicaquelosresultadosgeneradosporelprogramasondiferentesalosregistradosen
eljuez.
Time Limit Exceeded.- Se da cuando el tiempo de proceso es mayor al esperado. Esto ocurre en los
casosqueexisteunasolucio´nma´seficientequeladesarrollada.Tambiensisuprogramaesta´enunciclo
ynotermina.
MemoryLimitExceeded.- Los programas generalmente deben resolverse utilizando 64kb o128kb de
memoriaramsiexcedenestoseproduceelerror.
OutputLimitExceeded.-Cuandoelarchivodesalidaesmayorqueelpermitidoseobtieneelerror.

388 Ape´ndiceA JuezVirtualdelaCarreradeInforma´tica
Figura A.6 Estadodeunproblemaenviado
CompileError.-Significaerrordecompilacio´n.EnjavapuedeindicarquesuclaseprincipalnoesMain.
Pararevisarelestado (figurA.6desuenv´ıo acceda almenu´ donde indica ESTADOpuede revisarsuenv´ıo
ingresandosuusuarioyelnu´merodelproblema.
A.6.
Competencias
Perio´dicamente, ya sea en clases o como tarea se crean competencias . Estas competencias son listas de
problemasqueseesperaquedebenresolverenuntiempoespecifico.Estaopcio´ntienevariaspestan˜as:
Standings.-Estaopcio´nnuestraeldetalledeproblemasenviados,resueltos,yelnu´merodeintentospara
resolverunproblema.
Statistics.- Muestra los problemas indicando como fueron resueltos, cuales fueron resuelto, y otras
estad´ısticas.
Enviar una solucio´n.- Para esto solo ingrese el nombre del problema y tendra´ todas las opciones para
enviarproblemastalcomoseexplico´ anteriormente.
Para establecer el orden de los participantes se toma la cantidad de problemas resueltos y el tiempo que
demoro´ enresolverlosproblemas.Enclasessolonosinteresaelnu´merodeproblemasresueltosynoas´ıel
nu´merodeintentos.

B
Errores comunes en tiempo de ejecu-
ci´on
Durantelaejecucio´ndeunprogramapuedenproducirsediversoserrores.Semuestranlosma´scomunes.
ArrayIndexOutOfBoundsException
Se produce cuando intentamos acceder a un vector (array) o cadena (String) con un index inva´lido (menor
que 0 o mayor que su longitud .). Por ejemplo si definimos un vector de taman˜o n el recorrido del mismo
debeserdesde0hastaunn 1.Esocompletalosnvaloresdeltaman˜odelmismo.Elrecorridocorrectoes:
−
for (int i= 0; i<n; i++){
.....
}
NumberFormatException
Se obtiene cuando un me´todo convierte una cadena a un nu´mero y esta cadena no puede ser convertido.
Cuando usamos Integer.parseInt y el argumento no es un nu´mero entero. Lo mismo puede ocurrir al leer
datosdelflujodeentrada.Elsiguientecomandoproporcionarae´steerror,dadoque,elargumentocontiene
elementosquenosonnu´meros.
Integer.parseInt("a123")
StackOverflowError
Ocurret´ıpicamentecuandounme´todorecursivoexcedelacapacidaddememoriaparaalmacenarlosvalores
intermedios.
NullPointerException
Ocurrecuandointentamosaccederaunobjetoconunavariabledereferenciacuyovaloractualesnull.
NoSuchElementException
Ocurrecuandotratamosdeleerma´salla´ delfinaldeunarchivo.Cuandoleemosdatosdeltecladonoocurre
porquesiemprepodemosseguiringresandodatos.
389

Bibliograf´ıa
A.V. Aho and J.D. Ullman. Foundations of Computer Science: C Edition. Principles of computer science
series. W. H. Freeman, 1994. ISBN 9780716782841. URL https://books.google.com.bo/books?id=
q7-HQgAACAAJ.
JonBentley. ProgrammingPearls(2NdEd.). ACMPress/Addison-WesleyPublishingCo.,NewYork,NY,
USA,2000. ISBN0-201-65788-0.
DavidM.Bressoud. FactorizationandPrimalityTesting. Springer-Verlag,1988.
GaryCornellCayS.Horstman. CoreJava2J2SE5.0Volume1. SunMicrosystemsPress,2005.
csgeek. Backtracking @ONLINE, May 2016. URL http://www.csegeek.com/csegeek/view/tutorials/
algorithms/backtrack/backtrack part2.php.
S.Dasgupta,C.H.Papadimitriou,andU.V.Vazirani. Algorithms. McGraw-HillEducation,2006.
RobertFisher. FibonacciApplicationsandStrategiesforTraders. Wiley,2010.
PeterGiblin. PrimesandProgramming. CambridgeUniversityPress,1993.
PaulBratleyGillesBrassard. FundamentalsofAlgoritms. PrinticeHall,1996.
StevenHalimandFelixHalim. CompetitiveProgramming. Lulu,2013.
Ron Knott. Fibonacci Numbers and the Golden Section. 2010. URL http://www.maths.surrey.ac.uk/
hosted-sites/R.Knott/Fibonacci/.
MarkKorenblitandVadimE.Levit. Fibonaccigraphsandtheirexpressions. CoRR,abs/1305.2647,2013.
URLhttp://arxiv.org/abs/1305.2647.
StevenS.SkienaMiguelA.Revilla. ProgrammingChallenges. Springer,2003.
JorgeTeranPommier. FundamentosdeProgramacio´n. JohonWiley,1993.
OrenPatashnikRonaldL.Graham,DonaldE.Knuth. ConcreteMathematics. AddisonWessley,1994.
MichaelSoltys. AnIntroductiontotheAnalysisofAlgorithms. WorldScientificPublishing,2012.
CharlesE.LeisersonThomasH.CormenandRonaldL.Rivest. IntroductiontoAlgorithms. Massachusetts
InstituteofTechnology,1990.
DavideWells. PrimeNumbers-TheMostMysteriousFiguresinMath. JohnWiley,2005.
Wikipedia. Levenshteindistance—wikipedia,thefreeencyclopedia,2016a. URLhttps://en.wikipedia.org/
w/index.php?title=Levenshtein distance&oldid=757041009. [Online;accessed28-December-2016].
Wikipedia. Problema de subsecuencia comu´n mas larga — wikipedia, la enciclopedia libre,
2016b. URL https://es.wikipedia.org/w/index.php?title=Problema de Subsecuencia Com%C3%BAn
mas Larga&oldid=94760716. [Internet;descargado10-enero-2017].
Wikipedia.Programaciondinamica—wikipedia,laenciclopedialibre,2016c.URLhttps://es.wikipedia.org/
w/index.php?title=Programaci%C3%B3n din%C3%A1mica&oldid=95719761. [Internet; descargado
27-diciembre-2016].
391

´
Indice de figuras
1.1 EstructuradeunprogramaJava . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.2 Especificarela´readetrabajoenEclipse . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
1.3 PantalladebienvenidadeEclipse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
1.4 EntornodetrabajodeEclipse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
1.5 Opcionesparacrearunproyecto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
1.6 Opcionesparacrearunaclase. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
1.7 Plantilladeprogramainicial . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
1.8 Programaparamostraruntexto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
1.9 Salidadelprograma . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
2.1 Direccionamientodelasvariablesenlamemoria . . . . . . . . . . . . . . . . . . . . . . . 19
4.1 Flujodeejecucio´ndeunif . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 52
4.2 Flujodeejecucio´ndeunifelse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 54
4.3 Diagramadelainstruccio´nfor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 59
4.4 Diagramadelainstruccio´nwhile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61
4.5 Diagramadelainstruccio´ndowhile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
4.6 ComoanidarCiclos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
4.7 Oscilacio´ndelapuertavaive´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 86
7.1 Definicio´ndeunvector . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145
7.2 Definicio´ndeunvectordecadenas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 146
7.3 Juegodebolos. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 151
9.1 EstructuradeunprogramaJava . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 187
12.1 Representacio´ndeunasecuenciadedatos . . . . . . . . . . . . . . . . . . . . . . . . . . . 246
12.2 Precondicio´ndeunasecuenciadedatos . . . . . . . . . . . . . . . . . . . . . . . . . . . . 247
12.3 Postcondicio´ndeunasecuenciadedatos . . . . . . . . . . . . . . . . . . . . . . . . . . . . 247
12.4 Invariantedeclasificacio´nporinsercio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . 248
12.5 Invariantedeclasificacio´nporseleccio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . 250
12.6 Invariantedeclasificacio´nra´pida . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 251
13.1 ArboldelarecursionparaelFibonacci5 . . . . . . . . . . . . . . . . . . . . . . . . . . . 273
16.1 GrafodeFibonacci . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 326
392

´INDICEDEFIGURAS 393
16.2 Grafoquerepresentalosve´rticesdespue´sdeutilizarunadelasdenominaciones. . . . . . . 329
16.3 Grafoquerepresentalosve´rticesdespue´sdeutilizarcadaunadelasdenominaciones. . . . . 329
16.4 Grafoquerepresentalosve´rticesdespue´sdeutilizarcadaunadelasdenominaciones. . . . . 330
16.5 Grafoquerepresentaelcortedeuntroncodetaman˜o4 . . . . . . . . . . . . . . . . . . . . 335
A.1 JuezVirtual . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 382
A.2 Registrodeusuarionuevo. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 383
A.3 Env´ıodeproblemas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 384
A.4 Enunciadodelejerciciodeprueba . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 385
A.5 Envio´ deunprograma . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 385
A.6 Estadodeunproblemaenviado . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 386

´
Indice de algoritmos
1 Modeloparaconstruirproblemasrecursivos . . . . . . . . . . . . . . . . . . . . . . . . . . 268
2 Ca´lculodelfactorialrecursivamente . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 269
3 Completandoelcasorecursivo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 269
4 Pruebadeprogramaparacalcularfactorialdelalgoritmo . . . . . . . . . . . . . . . . . . . . 269
5 Ca´lculodelfactorialiterativamente . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
6 Estructuraba´sicaparacomenzar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
7 Estructuraba´sicaconflujodelectura . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
8 Estructuraconcasobase . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 271
9 Programarecursivoparaimprimirunacadenaenordeninverso . . . . . . . . . . . . . . . . 271
10 Ca´lculorecursivodelma´ximocomu´ndivisor . . . . . . . . . . . . . . . . . . . . . . . . . . 272
11 Nu´merosdeFibonaccisolucio´nrecursiva . . . . . . . . . . . . . . . . . . . . . . . . . . . . 273
12 Recordandolosvalorescalculados . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 274
13 Recordandolosvalorescalculados . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 274
14 Solucio´niterativa . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 275
15 Ca´lculodefactoresbinomiales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 276
16 Calculodefactoresbinomialesiterativamente . . . . . . . . . . . . . . . . . . . . . . . . . . 277
17 Solucio´nrecursiva . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 278
18 Generarsecuencias . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 279
19 Generarsecuenciasiterativamente . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 280
20 Generarlaspermutacionesdeunasecuencia . . . . . . . . . . . . . . . . . . . . . . . . . . 280
21 Generartodaslaspermutaciones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 281
22 Generartodoslossubconjuntos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 281
23 Generartodoslossubconjuntositerativamente . . . . . . . . . . . . . . . . . . . . . . . . . 282
24 Hallarlossubconjuntosquesumanunvalor . . . . . . . . . . . . . . . . . . . . . . . . . . 282
25 Verificarsiesunaceldava´lida . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 300
26 Buscarlasolucio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 301
27 Verificarsiesunaposiblesolucion. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 302
395

396 ´INDICEDEALGORITMOS
28 Llamadaalafuncio´nderetroceso . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 302
29 Verificarsiesunaposiblesolucion. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 303
30 Hallarelsubconjuntosolucio´ntrivial . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 309
31 Solucio´ncuadra´tica. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 310
32 Solucio´ncuadra´ticaconvectoracumulado . . . . . . . . . . . . . . . . . . . . . . . . . . . 310
33 Solucio´nlogaritmica . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 311
34 Solucio´nlineal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 312
35 Hallarlamatrizacumulada . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 314
36 Hallarelnu´merom´ınimodemonedas,usandounarreglounidimensional . . . . . . . . . . . 331
37 Hallarelnu´merom´ınimodemonedas,usandounarreglobidimensional . . . . . . . . . . . . 333
38 Implementacio´ndirectadelaecuacionderecurrenciade16.6.1 . . . . . . . . . . . . . . . . 337
39 Implementacio´nrecordandosolucionesanterioresdelaecuacionderecurrenciade16.6.1 . . 338
40 Solucio´nbottomupalaecuacio´nrecurrencia16.5 . . . . . . . . . . . . . . . . . . . . . . . 339
41 Recostruyendolasolucio´ndelaecuacio´nrecurrencia16.5 . . . . . . . . . . . . . . . . . . . 340
42 Algoritmoqueimplementedelaecuacionderecurrenciade16.7.1. . . . . . . . . . . . . . . 345
43 Algoritmoqueimplementedelaecuacionderecurrenciade16.7.1iterativamente . . . . . . . 346
44 Algoritmoparareconstruirlasecuenciadecambiosenladistanciadeedicio´n . . . . . . . . . 349
45 Algoritmoparahallarlasimilituddedoscadenas . . . . . . . . . . . . . . . . . . . . . . . . 356
46 Algoritmoparahallarlasimilituddedoscadenas . . . . . . . . . . . . . . . . . . . . . . . . 357
47 Implementacio´ndelalgoritmosubsetSum . . . . . . . . . . . . . . . . . . . . . . . . . . . . 363
48 Implementacio´ndelalgoritmoiterativodesubsetSum . . . . . . . . . . . . . . . . . . . . . 364

´
Indice alfab´etico
8reinas,301 Eficiencia,240
Backtracking,299
Accepted,384
Agrupamientodeinstrucciones,51 Caching,274
Algoritmo,15 Cadenas
AlgoritmodeKadane,309 Convertirtipodatos,95
And,55 Definicio´n,91
Anidar,64 Lecturadelteclado,94
Aplicacio´ndemanejodebits,32 Me´todos,92
aplicacionesdelacriba,205 Recorrido,91
Aritme´ticaba´sica,119 Cambiareltipodedatos,35
Aritme´ticamodular,127,128 Caracteresascii,21
aplicaciones,128 Caracteresespeciales,23
Propiedades,128 Carmichael,208
ArrayList Cast,35
Me´todos,171 Ciclo
Arreglos Anidar,63
Cadenas,146 For,58
Definicio´n,145 While,61
Ejemplos,147 Whiledo,62
Ejercicios,152 ClaseMath,34
Me´todos,152 Clases,190
Matrices,165 Clasificacio´n,239,242
Sintaxis,145 Arrays,243
Split,146 Burbuja,247
Unidimensionales,145 Eficiencia,248
Valorinicial,147 CompareTo,244
ArreglosDina´micos,169 Insercio´n,248
ArreglosMultidimensionales,165 Invariante,248
Cuadradoma´gico,166 Java,243
Definicio´n,165 Lineal,253
Dimensio´nvariable,168 Eficiencia,254
Ejercicios,166 Pivote,251
Atkin,203 Postcondicio´n,247
Precondicio´n,247
Bu´squeda,239 Ra´pida,251
Binaria,240 Representacio´n,246
Eficiencia,239 Seleccio´n,250
Secuencial,239,240 Eficiencia,250
397

398 ´INDICEALFABE´TICO
Invariante,250 Ejemplodesalida,382
Sort,243 Entrada,382
Coeficientesbinomiales,275 Env´ıodeproblemas,381
Solucio´niterativa,276 Eratostenes,201
solucio´nrecursiva,276 Errores
Competencias,386 Lo´gica,16
Compilador,1 Sintaxis,16
CompileError,386 Errorescomunes,387
Constantes,19 Erroresdedesborde,18
Constructor,191 Erroresderedondeo,18,38
Construirycompilarunprograma EstructuradedirectoriosdeEclipse,9
Eclipse,4 Estructuradepila,267
Editordetextos,1 EstructuradeunprogramaJava,2,187
Contarfactoresprimos,205 Estructurascondicionales,52
Cortedetroncos Estructurasdecontrol,51
Ecuacio´nderecurrencia,337 Euclides,131
Enunciado,335 Exponenciacio´nra´pida,129
Grafo,335
Factoresprimos,206
Reconstruirlasolucio´n,339
Factorial,268
Solucio´nbottom-up,338
Ecuacio´nderecurrencia,268
Solucio´ndeprogramacio´ndina´mica,337
Factorizacio´n,206
Solucio´ntop-down,338
Fermat,208
Criba
Fibonacci,227,272
Atkin,203
A´rbolderecursio´n,272
Eratostenes,201
Ecuacio´nderecurrencia,272
lineal,204
grafo,326
Nu´meroau´reo,228
Descripcio´n,382
Programas,227
Desplazamientodebits,29
Propiedades,231
Desplieguedenu´merosconformato,23
Solucio´niterativa,274
Direccio´nweb,381
Tria´ngulodePascal,230
Distanciadeedicio´n
Foreach,147
Ecuacio´nderecurrencia,345
Formatodesalida,23
Enunciado,344
Funciones,188
Grafo,347
Ejemplo,189
Reconstruiraccionesrealizadas,348
Solucio´nconprogramacio´ndina´mica,346
Geome´trica,125
Transformaciones,344
grafo
Divisibilidad,127
definicio´n,326
Divisorcomu´n,127
grafodirigido
hallartodosloscaminos,327
Eclipse,3
Eficiencia,239,253
Herramientasdedesarrollo,3,187
Ejemplodeentrada,382
EjemplodeExpresionesaritme´ticas,34 IDE,3

´INDICEALFABE´TICO 399
If,52 Generacio´n,201
Ifelse,53 Nombredelprograma,382
Ifelseif,54 NombresdeVariables,17
Ineficiencia,248 Not,56
Ingresar,381
Instalacio´ndeEclipse,4 OpenJava,1
Interpretacio´ndelosdatos,22 Operadorand,30
Invariante,239 Operadoror,31
Operadorxor,31
Lectura
Operadoresaritme´ticos,33
Lotes,64
Operadorescondicionales,52
Lecturadelteclado,36
Operadoresdeasignacio´n,35
Lenguaje,1
Operadoresparanu´merosbinarios,29
Logaritmos,123
Or,56
Definicio´n,123
Oracle,1
Propiedades,123
ordentopolo´gico
grafodirigido,326
Ma´ximocomu´ndivisor,130,131,272
OutputLimitExceeded,385
binario,132
Propiedades,130
Pagarconmonedas
Me´tododeretroceso,299
Complejidad,331
Me´todos,187
Enunciado,328
Ejemplo,192
Solucio´nbasadaenarreglobidimensional,332
M´ınimocomu´nmu´ltiplo,132
Solucio´n basada en arreglo unidimensional,
Manejodeexcepciones,96
330
Math,34
Solucio´ngeneral,329
Media,147
Permutaciones,280
MemoryLimitExceeded,385
Postcondicio´n,239
Miller-Rabin,208
Potencia,34
Moda,149
Precondicio´n,239
Nu´meroau´reo,228 PresentationError,384
Nu´meros Probableprimo,211
Binarios,123 Procedimientos,188,189
Cambiodebase,122 Programa
Componer,121 CribaEratostenes,202
Descomponer,121 DivisionesSucesivas,199
Fibonacci,127 EjemplodeRsa,212
Hexadecimales,123 Excluyemu´ltiplosconocidos,200
Octales,123 Factorizar,206
Perfectos,126 Miller-Rabin,208
Primos,127 Primode512bits,211
Triangulares,126 Programacio´ndina´mica
Nu´merosgrandes,210 Definicio´n,325
Nu´merosprimos,199,202 programacio´ndina´mica
Definicion,199 grafodirigido,326

400 ´INDICEALFABE´TICO
grafos,326 Solucio´ntrivial,355
optimalidad,325 subsetsum
PropiedadesOperadorescondicionales,56 ecuacio´nderecurrencia,362
Pruebadeprimalidad,207 enunciado,359
Pseudolenguaje,16 recosntruyendolasolucio´n,364
representacio´nconungrafo,359
Ra´ızcuadrada,34 solucio´ntrivial,359
Recursividad,267 solucioniterativa,362
Piladerecursio´n,270 Sumatoria
Registro,381 propiedades,125
RSA,211 Switch,57
Salida,382 Teor´ıadenu´meros,119
Salidaporpantalla,22 Teoremafundamentaldelanumeracio´n,120
Scanner,36 Testdeprimalidad,199
Me´todos,37 TimeLimitExceeded,385
Secuencias,279 Tiposdedatos,17
Importantes,125 Clases,20
Serie Nume´ricos,17,119
Concepto,124 Tria´ngulodePascal,230
Aritme´tica,124
Variables,19
Geome´trica,124
Variablesglobales,189
Importantes,125
Variableslocles,189
Srmo´nica,125
Varianza,148
Sistemadenumeracio´n,119
Vector
Solucio´n
Me´todos,170
Casiprimos,216
Primosredondos,213
WrongAnswer,385
Ssubsecuenciacomu´nma´sgrande
Enunciado,354
standings,386
Statistics,386
Subvectorma´ximo
Divideyvencera´s,310
Enunciado,309
Problemaendosdimensiones,312
Solucio´ncuadra´tica,310
solucio´nLineal,311
Solucio´nlogar´ıtmica,310
Solucio´ntrivial,309
Subconjuntos,280
Subsecuenciacomu´nma´sgrande
Ecuacio´nderecurrencia,356
Reconstruirlasolucio´n,356
Solucio´ndeprogramacio´ndina´mica,355