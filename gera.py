M='contato.bonsaimaisfacilchanel@gmail.com'
A=f'<a href="mailto:{M}">{M}</a>'
G='<a href="https://policies.google.com/privacy">Google</a> · <a href="https://firebase.google.com/support/privacy">Firebase</a>'
def pagina(arq,titulo,blocos):
    nav=' · '.join(f'<a href="#{l}">{n}</a>' for l,n in [('pt','Português'),('en','English'),('es','Español')])
    corpo=''.join(f'<section id="{l}" lang="{l}">{blocos[l]}</section>' for l in ['pt','en','es'])
    open(arq,'w').write(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo}</title><style>body{{max-width:640px;margin:auto;padding:20px;font:16px/1.6 system-ui,sans-serif;color:#2c332b;background:#fbfaf6}}h1{{font-size:24px}}h2{{font-size:18px;margin-top:24px}}a{{color:#1f756f;overflow-wrap:anywhere}}section{{border-top:1px solid #ddd8c6;margin-top:24px}}</style><p>{nav}</p>{corpo}</html>')
def blocos(t): return ''.join(f'<h2>{h}</h2>{c}' for h,c in t)
def lista(*i): return '<ul>'+''.join(f'<li>{x}</li>' for x in i)+'</ul>'

pagina('privacidade.html','Brotchi: Política de Privacidade',{
'pt':'<h1>Brotchi: Política de Privacidade</h1><p>Atualizada em 25/12/2026. Vale para o app Brotchi: Meu Bichinho Planta.</p>'+blocos([
('Sem conta','<p>Você pode jogar sem criar conta. O progresso e as preferências ficam no seu celular.</p>'),
('Com conta (opcional)','<p>Guardamos:</p>'+lista('e-mail e um identificador da conta;','nome e foto do perfil, se você entrar com Google;','o progresso do jogo (plantas, moedas, itens e estatísticas).')+'<p>Usamos esses dados só para o login e para recuperar seu jogo. A senha é tratada pelo Firebase Authentication e não temos acesso a ela.</p>'),
('Anúncios',f'<p>Os anúncios com recompensa são opcionais e exibidos pelo Google AdMob, que pode coletar o identificador de publicidade, endereço IP, dados do aparelho e de interação com anúncios. Quando a lei exigir, pediremos seu consentimento. Veja: {G}.</p>'),
('Permissões','<p>Notificações: lembretes criados no próprio aparelho. Galeria: salvar as fotos do jogo quando você pedir. O compartilhamento só acontece quando você toca no botão.</p>'),
('Compartilhamento e armazenamento','<p>Não vendemos seus dados. Eles são processados pelo Google (Firebase e AdMob), que pode usar servidores em outros países. A conexão é criptografada.</p>'),
('Exclusão e seus direitos',f'<p>Exclua a conta no app (ícone de pessoa → Excluir minha conta) ou pela <a href="excluir-conta.html">página de exclusão</a>. Você pode pedir acesso, correção ou cópia dos seus dados (LGPD) por {A}.</p>'),
('Idade','<p>O Brotchi não é direcionado a menores de 13 anos.</p>'),('Contato',f'<p>{A}</p>')]),
'en':'<h1>Brotchi: Privacy Policy</h1><p>Updated December 25, 2026. Applies to the app Brotchi: Meu Bichinho Planta.</p>'+blocos([
('Without an account','<p>You can play without an account. Progress and preferences stay on your phone.</p>'),
('With an account (optional)','<p>We store:</p>'+lista('email and an account identifier;','profile name and photo, if you sign in with Google;','game progress (plants, coins, items and statistics).')+'<p>This data is used only for sign-in and to restore your game. Passwords are handled by Firebase Authentication; we cannot see them.</p>'),
('Ads',f'<p>Rewarded ads are optional and served by Google AdMob, which may collect the advertising ID, IP address, device data and ad interactions. Where the law requires it, we ask for your consent. See: {G}.</p>'),
('Permissions','<p>Notifications: reminders created on your device. Gallery: saving game photos when you ask. Sharing happens only when you tap the button.</p>'),
('Sharing and storage','<p>We do not sell your data. It is processed by Google (Firebase and AdMob), which may use servers in other countries. Connections are encrypted.</p>'),
('Deletion and your rights',f'<p>Delete your account in the app (person icon → Delete my account) or through the <a href="excluir-conta.html#en">deletion page</a>. To request access, correction or a copy of your data, write to {A}.</p>'),
('Age','<p>Brotchi is not directed to children under 13.</p>'),('Contact',f'<p>{A}</p>')]),
'es':'<h1>Brotchi: Política de Privacidad</h1><p>Actualizada el 25/12/2026. Aplica a la app Brotchi: Meu Bichinho Planta.</p>'+blocos([
('Sin cuenta','<p>Puedes jugar sin crear una cuenta. El progreso y las preferencias quedan en tu celular.</p>'),
('Con cuenta (opcional)','<p>Guardamos:</p>'+lista('correo y un identificador de cuenta;','nombre y foto del perfil, si entras con Google;','el progreso del juego (plantas, monedas, objetos y estadísticas).')+'<p>Usamos estos datos solo para el inicio de sesión y para recuperar tu partida. La contraseña la gestiona Firebase Authentication y no tenemos acceso a ella.</p>'),
('Anuncios',f'<p>Los anuncios con recompensa son opcionales y los muestra Google AdMob, que puede recopilar el identificador de publicidad, la dirección IP, datos del aparato e interacciones con anuncios. Cuando la ley lo exija, pediremos tu consentimiento. Consulta: {G}.</p>'),
('Permisos','<p>Notificaciones: recordatorios creados en tu aparato. Galería: guardar fotos del juego cuando lo pidas. Solo se comparte cuando tocas el botón.</p>'),
('Uso compartido y almacenamiento','<p>No vendemos tus datos. Los procesa Google (Firebase y AdMob), que puede usar servidores en otros países. La conexión está cifrada.</p>'),
('Eliminación y tus derechos',f'<p>Elimina tu cuenta en la app (icono de persona → Eliminar mi cuenta) o desde la <a href="excluir-conta.html#es">página de eliminación</a>. Para pedir acceso, corrección o copia de tus datos, escribe a {A}.</p>'),
('Edad','<p>Brotchi no está dirigido a menores de 13 años.</p>'),('Contacto',f'<p>{A}</p>')])})

def excl(titulo,app,semapp,assunto,apaga,prazo):
    link=f'<a href="mailto:{M}?subject={assunto.replace(" ","%20")}">{M}</a>'
    return f'<h1>{titulo}</h1>'+blocos([(app[0],f'<p>{app[1]}</p>'),(semapp[0],f'<p>{semapp[1].format(link,assunto)}</p>'),(apaga[0],f'<p>{apaga[1]}</p><p>{prazo}</p>')])
pagina('excluir-conta.html','Brotchi: excluir conta',{
'pt':excl('Brotchi: excluir minha conta',('Pelo app','Abra o Brotchi, toque no ícone de pessoa, depois em <b>Excluir minha conta</b> e confirme.'),('Sem o app','Envie um e-mail para {0} com o assunto <b>{1}</b>, a partir do e-mail cadastrado na conta.'),'Excluir conta Brotchi',('O que é apagado','A conta (e-mail, nome e identificador) e o jogo salvo na nuvem. O progresso guardado no celular sai ao desinstalar o app ou limpar os dados dele.'),'Pedidos por e-mail são atendidos em até 30 dias.'),
'en':excl('Brotchi: delete my account',('In the app','Open Brotchi, tap the person icon, then <b>Delete my account</b> and confirm.'),('Without the app','Email {0} with the subject <b>{1}</b>, from the address registered on the account.'),'Delete Brotchi account',('What is deleted','The account (email, name and identifier) and the game saved in the cloud. Progress on your phone is removed when you uninstall the app or clear its data.'),'Email requests are handled within 30 days.'),
'es':excl('Brotchi: eliminar mi cuenta',('En la app','Abre Brotchi, toca el icono de persona, luego <b>Eliminar mi cuenta</b> y confirma.'),('Sin la app','Envía un correo a {0} con el asunto <b>{1}</b>, desde el correo registrado en la cuenta.'),'Eliminar cuenta Brotchi',('Qué se elimina','La cuenta (correo, nombre e identificador) y la partida guardada en la nube. El progreso del celular se borra al desinstalar la app o limpiar sus datos.'),'Las solicitudes por correo se atienden en hasta 30 días.')})
open('index.html','w').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Brotchi</title><body style="font:18px/2 system-ui;padding:24px"><h1>Brotchi</h1><a href="privacidade.html">Política de Privacidade</a><br><a href="excluir-conta.html">Excluir conta</a>')
