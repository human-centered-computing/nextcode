// nextledger-abci is a private, synthetic test server, not a public API.
package main

import (
	"flag"
	"log"
	"os"
	"os/signal"
	"syscall"

	"github.com/cometbft/cometbft/abci/server"
	"github.com/human-centered-computing/NextLedger/app/abciapp"
)

func main() {
	dir := flag.String("state-dir", "./ledger-state", "independent state directory")
	addr := flag.String("listen", "tcp://127.0.0.1:26658", "private ABCI socket")
	flag.Parse()
	app, err := abciapp.Open(*dir)
	if err != nil {
		log.Fatal(err)
	}
	s, err := server.NewServer(*addr, "socket", app)
	if err != nil {
		log.Fatal(err)
	}
	if err = s.Start(); err != nil {
		log.Fatal(err)
	}
	defer s.Stop()
	ch := make(chan os.Signal, 1)
	signal.Notify(ch, os.Interrupt, syscall.SIGTERM)
	defer signal.Stop(ch)
	<-ch
}
