// Runs one SPARQL query with Apache Jena GeoSPARQL functions enabled and prints
// the results as SPARQL JSON. Usage: java RunGeoSparql.java <query.rq> <data.ttl>...
import org.apache.jena.geosparql.configuration.GeoSPARQLConfig;
import org.apache.jena.query.*;
import org.apache.jena.rdf.model.*;
import org.apache.jena.riot.RDFDataMgr;
import java.nio.file.*;

public class RunGeoSparql {
    public static void main(String[] args) throws Exception {
        GeoSPARQLConfig.setupNoIndex();
        Model model = ModelFactory.createDefaultModel();
        for (int i = 1; i < args.length; i++) RDFDataMgr.read(model, args[i]);
        String query = Files.readString(Path.of(args[0]));
        try (QueryExecution qe = QueryExecutionFactory.create(query, model)) {
            ResultSetFormatter.outputAsJSON(System.out, qe.execSelect());
        }
    }
}
