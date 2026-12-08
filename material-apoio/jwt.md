Antes: não havia refresh token. O access token expirava em 30 minutos e a API respondia 401, então o usuário tinha que fazer login de novo.

Agora: implementei refresh token. Os 28 testes passam e a migration ab5f222a8391 aplicou no Postgres.

Como funciona

1. POST /auth/login devolve um access_token (JWT, agora 15 min) e um refresh_token (opaco, 7 dias).
2. O cliente usa o access token em cada requisição. Quando ele expira e vem 401, o cliente chama POST /auth/refresh com o refresh token e recebe um novo par.
3. Rotação: cada refresh token só vale uma vez. Ao usá-lo, ele é revogado e você recebe outro.
4. Detecção de roubo: se um token já usado for reapresentado, toda a sessão (a "família" de tokens daquele login) é revogada. Quem roubou e quem é o dono legítimo são deslogados.
5. No banco: a tabela refresh_tokens guarda só o hash SHA-256 do token. Um vazamento do banco não expõe tokens utilizáveis.
6. Revogação: POST /auth/logout encerra a sessão. Trocar a senha encerra todas as sessões do usuário. Usuário desativado não consegue renovar.

Por que dois tokens: o access token é validado sem consultar o banco e dura pouco, então um roubo tem janela curta. O refresh token fica no banco e dá para revogá-lo.